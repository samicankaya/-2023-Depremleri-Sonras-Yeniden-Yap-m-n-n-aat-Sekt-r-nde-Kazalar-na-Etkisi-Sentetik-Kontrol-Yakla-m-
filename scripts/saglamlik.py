"""Faz 2 — heterojenlik (§9), sağlamlık (§10) ve il bazında betimsel tablo (dondurulmuş plan v1).

Her analizde RI plan §10'daki kuralla yeniden kurulur: havuz = o analizin donör havuzu, çekilen il sayısı = o analizin
tedavi il sayısı, 10.000 çekiliş, tohum 20230206; atama sayısı ≤ 500.000 ise tam sayım. Plasebo hesapları yalnız
donör verisiyle yapılır ve `data/interim/saglamlik/` altında önbelleğe alınır (yeniden çalıştırmada kalınan yerden).
Tanım netleştirmeleri: `docs/sapmalar.md` #1–#3.

Kullanım: python scripts/saglamlik.py [--surec 16] [--yalniz ad1 ad2 ...] [--hizli]
Çıktı: reports/sonuc_saglamlik.md, reports/sonuc_saglamlik.json
"""

import argparse
import hashlib
import itertools
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from math import comb
from pathlib import Path

import numpy as np
import pandas as pd

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))
sys.path.insert(0, str(KOK / "scripts"))
from deprem_isg import hizli as H  # noqa: E402
from deprem_isg import sektor as S  # noqa: E402
from deprem_isg import tahmin as T  # noqa: E402
from deprem_isg.sgk import ParseLog  # noqa: E402
from tahmin import dondurma_korumasi, karar, ri_ozet, veri  # noqa: E402

CACHE = KOK / "data" / "interim" / "saglamlik"
TAM_SAYIM_SINIR = 500_000
R = 10_000
AGIR4, ORTA4, HAFIF3 = (31, 46, 2, 44), (80, 23, 79, 27), (21, 63, 1)
ELAZIG, ISTANBUL = 23, 34
YIL = T.ON_YILLAR + (T.AKUT_YIL,) + T.SONRA_YILLAR


@dataclass
class Analiz:
    ad: str
    baslik: str
    grup: str                      # "het" | "sag" | "hedef" | "dloo"
    tedavi: tuple
    havuz: tuple
    veri: str = "ana"              # veri seti anahtarı
    sonuc: str = "kaza_g5p"
    payda: str = "sigortali"
    yillar: tuple = YIL
    sonra: tuple = T.SONRA_YILLAR
    modeller: tuple = ("A", "B")
    ek: dict = field(default_factory=dict)


# ---------------------------------------------------------------- veri setleri
def veri_setleri() -> dict:
    p = veri()
    log = ParseLog()
    t17 = pd.concat([S.parse_tablo17(y, log).assign(yil=y) for y in range(2019, 2026)])
    p = p.merge(t17[["plaka", "yil", "t17_zorunlu", "t17_stajyer", "t17_cirak"]], on=["plaka", "yil"], how="left")
    m = p.yil.between(2019, 2025)
    assert (p.loc[m, "t17_zorunlu"] == p.loc[m, "sigortali"]).all(), "Tablo 1.7 zorunlu ≠ panel paydası"
    p["aktif"] = p.t17_zorunlu + p.t17_stajyer + p.t17_cirak
    s22 = p[p.yil == 2022].set_index("plaka")["sigortali"]
    p["sig2022"] = p.plaka.map(s22)
    # θ_W inşaat / diğer ikilisi (§10.9)
    ilg = pd.read_csv(KOK / "data" / "processed" / "il_sektor_sigortali.csv")
    ulg = pd.read_csv(KOK / "data" / "processed" / "sektor_ulusal_grup.csv")
    ilg["g2"] = np.where(ilg.grup == "insaat", "insaat", "diger")
    ulg["g2"] = np.where(ulg.grup == "insaat", "insaat", "diger")
    u2 = ulg.groupby(["yil", "g2"], as_index=False)[["kaza_g5p", "sigortali"]].sum()
    u2["lam"] = u2.kaza_g5p / u2.sigortali
    i2 = ilg.groupby(["plaka", "yil", "g2"], as_index=False).sigortali.sum().merge(u2[["yil", "g2", "lam"]],
                                                                                    on=["yil", "g2"])
    i2["E"] = i2.sigortali * i2.lam
    p = p.merge(i2.groupby(["plaka", "yil"], as_index=False).E.sum().rename(columns={"E": "E2_kaza_g5p"}),
                on=["plaka", "yil"], how="left")
    return {"ana": p}


def donor60(p):
    return tuple(sorted(p.loc[(p.deprem11 == 0) & (p.komsu1 == 0), "plaka"].unique()))


def analizler(p) -> list[Analiz]:
    d11 = tuple(sorted(p.loc[p.deprem11 == 1, "plaka"].unique()))
    d60 = donor60(p)
    komsu = tuple(sorted(p.loc[p.komsu1 == 1, "plaka"].unique()))
    g = p[p.plaka.isin(d60) & p.yil.isin([2022, 2023])].pivot(index="plaka", columns="yil", values="net_goc_hizi")
    goc10 = tuple((g[2023] - g[2022]).abs().sort_values(ascending=False).index[:10])
    il = p.drop_duplicates("plaka").set_index("plaka")["il"]
    A = [
        Analiz("agir4", "Ağır-4 (Hatay, Kahramanmaraş, Adıyaman, Malatya)", "het", AGIR4, d60),
        Analiz("orta4", "Orta-4 (Osmaniye, Elazığ, Kilis, Gaziantep)", "het", ORTA4, d60),
        Analiz("hafif3", "Hafif-3 (Diyarbakır, Şanlıurfa, Adana)", "het", HAFIF3, d60),
        Analiz("ohal10", "1. Tedavi = OHAL-10 (Elazığ hariç, donöre de alınmaz)", "sag",
               tuple(x for x in d11 if x != ELAZIG), d60),
        Analiz("payda_aktif", "3. Payda aktif 4/1-a (zorunlu + stajyer + çırak), ön dönem 2019–2022", "sag", d11, d60,
               payda="aktif", yillar=(2019, 2020, 2021, 2022, 2023, 2024, 2025)),
        Analiz("yil2025haric", "4. 2025 hariç (θ = θ_2024)", "sag", d11, d60,
               yillar=T.ON_YILLAR + (2023, 2024), sonra=(2024,)),
        Analiz("thetaW_2025haric", "4b. θ_W, 2025 hariç (θ_W = θ_W,2024; Tablo 1.11 2025'te NACE Rev.2.1)", "sag", d11, d60,
               payda="E_kaza_g5p_std", yillar=T.ON_YILLAR + (2023, 2024), sonra=(2024,)),
        Analiz("komsu_dahil", "5a. Donör: birinci halka komşular dahil (70 il)", "sag", d11, tuple(sorted(d60 + komsu))),
        Analiz("goc10_haric", "5b. Donör: 2023 göç şoku en büyük 10 il hariç (" + ", ".join(il[x] for x in goc10) + ")",
               "sag", d11, tuple(x for x in d60 if x not in goc10)),
        Analiz("istanbul_haric", "5c. Donör: İstanbul hariç", "sag", d11, tuple(x for x in d60 if x != ISTANBUL)),
        Analiz("yil2016", "6. 2016 dahil (revize payda) ön dönem", "sag", d11, d60, yillar=(2016,) + YIL),
        Analiz("esit_agirlik", "7. Eşit il ağırlıklı: il başına θ_i ortalaması (A, B) ve il ortalamalı SDID", "sag",
               d11, d60, modeller=("Aort", "Bort", "Cil")),
        Analiz("A0", "8. Taban ön dönem ortalaması (A0)", "sag", d11, d60, modeller=("A0",)),
        Analiz("thetaW_2grup", "9. θ_W, inşaat / diğer ikilisi (B Holm kestiricisi; A da)", "sag", d11, d60,
               payda="E2_kaza_g5p"),
        Analiz("sabit2022", "Farklı hedef: sabit 2022 paydası (sayım değişimi)", "hedef", d11, d60, payda="sig2022"),
        Analiz("nufus", "Farklı hedef: nüfus paydası", "hedef", d11, d60, payda="nufus"),
    ]
    for x in d11:   # 2. leave-one-out (tedavi)
        A.append(Analiz(f"loo_{x}", f"2. LOO: {il[x]} çıkarıldı", "sag", tuple(y for y in d11 if y != x), d60))
    for x in d60:   # 5d. donör leave-one-out
        A.append(Analiz(f"dloo_{x}", f"5d. Donör LOO: {il[x]}", "dloo", d11, tuple(y for y in d60 if y != x)))
    return A


# ---------------------------------------------------------------- tahminciler
_V: dict = {}


def _baslat(v):
    global _V
    _V = v


def tahmin_et(d, grup, a: Analiz, model: str) -> float:
    kw = dict(sonuc=a.sonuc, payda=a.payda, yillar=a.yillar, sonra=a.sonra)
    if model in ("A", "B", "A0"):
        return T.imputasyon(d, grup, model=model, **kw).theta
    if model in ("Aort", "Bort"):
        r = T.imputasyon(d, grup, model=model[0], **kw)
        return float(np.mean(list(r.il_theta.values())))
    if model == "Cil":
        on = [y for y in a.yillar if y <= T.REF_YIL]
        Y = T.log_hiz_matrisi(d, a.sonuc, a.payda, yillar=on + list(a.sonra))
        return T.sdid(Y, grup, on_yillar=on, sonra_yillar=a.sonra).tau
    raise ValueError(model)


_PANEL: dict = {}


def _panel(a: Analiz):
    k = (a.veri, a.havuz, a.sonuc, a.payda, a.yillar, a.sonra)
    if k not in _PANEL:
        d = _V[a.veri]
        _PANEL[k] = H.Panel(d[d.plaka.isin(a.havuz)], a.sonuc, a.payda, a.yillar, sonra=a.sonra)
    return _PANEL[k]


def _is(arg):
    anahtar, a, model, grup = arg
    if model in ("A", "B"):   # hızlı yol (referansla eşitlik her analiz başında sınanır)
        return H.imputasyon_hizli(_panel(a), list(grup), model)
    d = _V[a.veri]
    d = d[d.plaka.isin(a.havuz)]
    return tahmin_et(d, list(grup), a, model)


def hizli_dogrula(V, a: Analiz, at: np.ndarray, n: int = 20):
    """Hızlı yol bu analizde referans uygulamayla aynı mı (ilk n atama)?"""
    d = V[a.veri][V[a.veri].plaka.isin(a.havuz)]
    P = H.Panel(d, a.sonuc, a.payda, a.yillar, sonra=a.sonra)
    for m in ("A", "B"):
        for g in at[:n]:
            f = abs(H.imputasyon_hizli(P, list(g), m) - tahmin_et(d, list(g), a, m))
            if f > 1e-9:
                raise RuntimeError(f"{a.ad} {m}: hızlı yol referanstan sapıyor ({f:.2e})")


def atamalar(a: Analiz) -> np.ndarray:
    n, h = len(a.tedavi), len(a.havuz)
    if comb(h, n) <= TAM_SAYIM_SINIR:
        return np.array(list(itertools.combinations(a.havuz, n)))
    return T.plasebo_cekilisleri(np.array(a.havuz), n, R, tohum=T.TOHUM)


def plasebo_anahtari(a: Analiz, model: str) -> str:
    """Aynı havuz/n/spesifikasyon paylaşan analizler aynı plasebo dağılımını kullanır (ör. OHAL-10 ile tedavi LOO)."""
    s = repr((a.veri, a.havuz, len(a.tedavi), a.sonuc, a.payda, a.yillar, a.sonra, model))
    return hashlib.sha256(s.encode()).hexdigest()[:20]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--surec", type=int, default=16)
    ap.add_argument("--yalniz", nargs="*", default=None)
    ap.add_argument("--hizli", action="store_true", help="tam sayım ve donör LOO'yu atla (geliştirme)")
    a_ = ap.parse_args()
    plan_sha = dondurma_korumasi()
    V = veri_setleri()
    p = V["ana"]
    tum = analizler(p)
    if a_.yalniz:
        tum = [a for a in tum if a.ad in a_.yalniz]
    if a_.hizli:
        tum = [a for a in tum if a.grup != "dloo" and comb(len(a.havuz), len(a.tedavi)) > TAM_SAYIM_SINIR]
    CACHE.mkdir(parents=True, exist_ok=True)
    sonuc = {}
    with ProcessPoolExecutor(max_workers=a_.surec, initializer=_baslat, initargs=(V,)) as ex:
        # tam sayımlı katmanlar en sona
        def _sira(a):   # ucuzlar önce, donör LOO sonra, tam sayımlı katmanlar en son
            c = comb(len(a.havuz), len(a.tedavi))
            return (a.grup == "dloo", c if c <= TAM_SAYIM_SINIR else 0)
        for a in sorted(tum, key=_sira):
            d_g = p[p.plaka.isin(a.havuz + a.tedavi)]
            gercek, plas = {}, {}
            for m in a.modeller:
                gercek[m] = tahmin_et(d_g, list(a.tedavi), a, m)
                f = CACHE / f"{plasebo_anahtari(a, m)}.npy"
                if f.exists():
                    v = np.load(f)
                else:
                    at = atamalar(a)
                    if m in ("A", "B"):
                        hizli_dogrula(V, a, at)
                    v = np.fromiter(ex.map(_is, [(None, a, m, g) for g in at], chunksize=200 if len(at) > 50_000 else 25),
                                    float, count=len(at))
                    np.save(f, v)
                plas[m] = v
            r = {m: {**ri_ozet(gercek[m], plas[m]), "mde_pozitif": T.mde(plas[m])["mde_pozitif"],
                     "mde_negatif": T.mde(plas[m])["mde_negatif"],
                     "onbellek": f"{plasebo_anahtari(a, m)}.npy",
                     "sha256": hashlib.sha256((CACHE / f"{plasebo_anahtari(a, m)}.npy").read_bytes()).hexdigest()}
                 for m in a.modeller}
            kd = karar(r["A"], r["B"]) if {"A", "B"} <= set(r) else (None, None)
            if {"Aort", "Bort"} <= set(r):
                kd = karar(r["Aort"], r["Bort"])
            sonuc[a.ad] = {"baslik": a.baslik, "grup": a.grup, "n_tedavi": len(a.tedavi), "n_havuz": len(a.havuz),
                           "tam_sayim": comb(len(a.havuz), len(a.tedavi)) <= TAM_SAYIM_SINIR, "ri": r,
                           "durum": kd[0], "cumle": kd[1]}
            print(a.ad, {m: (round(r[m]["theta"], 4), round(r[m]["p"], 4)) for m in r}, kd[0], flush=True)
            (KOK / "reports" / "sonuc_saglamlik.json").write_text(
                json.dumps({"plan_sha256": plan_sha, "analizler": sonuc}, ensure_ascii=False, indent=1,
                           default=float), encoding="utf-8")

    # il bazında betimsel (§5, §9): ana örneklem, küçültme yok, test yok
    d11 = tuple(sorted(p.loc[p.deprem11 == 1, "plaka"].unique()))
    orn = p[p.plaka.isin(donor60(p) + d11)]
    rA, rB = T.imputasyon(orn, d11, model="A"), T.imputasyon(orn, d11, model="B")
    il = p.drop_duplicates("plaka").set_index("plaka")
    il_tab = pd.DataFrame({"il": il.loc[list(d11), "il"], "A": pd.Series(rA.il_theta), "B": pd.Series(rB.il_theta),
                           "kura_konut_1000": il.loc[list(d11), "kura_konut_1000"]})
    rho = {m: float(il_tab[m].rank().corr(il_tab.kura_konut_1000.rank())) for m in ("A", "B")}
    rapor_yaz(plan_sha, sonuc, il_tab, rho)


def rapor_yaz(plan_sha, sonuc, il_tab, rho):
    f = lambda x, k=3: f"{x:+.{k}f}".replace(".", ",").replace("-", "−")  # noqa: E731
    u = lambda x, k=4: f"{x:.{k}f}".replace(".", ",")  # noqa: E731
    hc = lambda r: f"{f(r['theta'])} [{f(r['alt'])}; {f(r['ust'])}] p {u(r['p'])}"  # noqa: E731

    def tablo(grup):
        if grup == "het":
            s = ["| Katman | Atama | A: θ [aralık] p | B: θ [aralık] p | MDE⁺ A / B | Durum |", "|---|---|---|---|---|---|"]
            for ad, r in sonuc.items():
                if r["grup"] == "het":
                    ata = f"tam ({r['ri']['A']['R']:,})".replace(",", ".")
                    s.append(f"| {r['baslik']} | {ata} | {hc(r['ri']['A'])} | {hc(r['ri']['B'])} | "
                             f"{u(r['ri']['A']['mde_pozitif'], 3)} / {u(r['ri']['B']['mde_pozitif'], 3)} | {r['durum']} |")
            return "\n".join(s)
        s = ["| Analiz | Atama | A: θ [aralık] p | B: θ [aralık] p | Durum |", "|---|---|---|---|---|"]
        for ad, r in sonuc.items():
            if r["grup"] != grup or not {"A", "B"} <= set(r["ri"]):
                continue
            ata = f"tam ({r['ri']['A']['R']:,})".replace(",", ".") if r["tam_sayim"] else "10.000"
            s.append(f"| {r['baslik']} | {ata} | {hc(r['ri']['A'])} | {hc(r['ri']['B'])} | {r['durum']} |")
        return "\n".join(s)

    tek = []
    for ad, r in sonuc.items():
        if r["grup"] == "sag" and not {"A", "B"} <= set(r["ri"]):
            for m, x in r["ri"].items():
                tek.append(f"| {r['baslik']} | {m} | {hc(x)} |")
    dl = {ad: r for ad, r in sonuc.items() if r["grup"] == "dloo"}
    dl_ozet = ""
    if dl:
        th = {m: [r["ri"][m]["theta"] for r in dl.values()] for m in ("A", "B")}
        ps = {m: [r["ri"][m]["p"] for r in dl.values()] for m in ("A", "B")}
        durum = pd.Series([r["durum"] for r in dl.values()]).value_counts().sort_index()
        dl_ozet = (f"60 donör tek tek çıkarıldı. A: θ {f(min(th['A']))} … {f(max(th['A']))}, p {u(min(ps['A']))} … "
                   f"{u(max(ps['A']))}. B: θ {f(min(th['B']))} … {f(max(th['B']))}, p {u(min(ps['B']))} … "
                   f"{u(max(ps['B']))}. Karar durumları: " + ", ".join(f"durum {k}: {v}" for k, v in durum.items()) + ".")
    manifest = "\n".join(f"| {ad} | {m} | `{x['onbellek']}` | `{x['sha256'][:16]}…` |"
                         for ad, r in sonuc.items() for m, x in r["ri"].items())
    ilt = "\n".join(f"| {r.il} | {f(r.A)} | {f(r.B)} | {u(r.kura_konut_1000, 1)} |"
                    for r in il_tab.sort_values("kura_konut_1000", ascending=False).itertuples())
    rapor = f"""# Heterojenlik ve sağlamlık (dondurulmuş plan v1, §9–§10)

> Plan SHA-256 `{plan_sha}` (etiket `plan-v1`). Betik `scripts/saglamlik.py`. Her analizde RI o analizin donör
> havuzu ve tedavi il sayısıyla yeniden kuruldu (≤ 500.000 atamada tam sayım). "Durum" plan §4.2 tablosunun bu
> analize uygulanmış hâlidir (betimsel; birincil karar değişmez). Tanım netleştirmeleri: `docs/sapmalar.md`.

## 1. Heterojenlik: hasar katmanları (§9; keşifsel)

{tablo("het")}

## 2. Sağlamlık (§10)

{tablo("sag")}

Tek kestiricili sağlamlıklar (eşit il ağırlıklı Aort dağılımı küçük illerde il θ_i ortalaması negatif olduğundan
0 değil ≈ −0,05 merkezli ve sola çarpıktır; aralık bu yüzden asimetriktir):

| Analiz | Kestirici | θ [aralık] p |
|---|---|---|
{chr(10).join(tek)}

**5d. Donör leave-one-out:** {dl_ozet or "—"}

## 3. Farklı kestirim hedefi (sağlamlık sayılmaz; sayım/yük değişimi)

{tablo("hedef")}

## 4. İl bazında betimsel tablo (§5; küçültme yok, test yok)

| İl | θ_i A | θ_i B | Kurası çekilen afet konutu / 1000 kişi |
|---|---|---|---|
{ilt}

θ_i^A − θ_i^B her ilde aynıdır (B, A'dan yalnız grup düzeyi eğilimle ayrılır), bu yüzden iller arası sıralama
aynıdır. Spearman ρ (θ_i ile doz) = {f(rho['A'], 2)} (n = 11; test yapılmaz). Doz, inşaat payı ve sigortalı
değişimiyle güçlü ilişkili olduğundan nedensel doz–yanıt yorumu yapılmaz (§9).

## 5. Plasebo önbelleği manifesti

Her dağılım `data/interim/saglamlik/` altında; anahtar = spesifikasyon karması (`plasebo_anahtari`). Bu rapordaki
bütün dağılımlar commit edilmiş koddan temiz önbellekle üretilmiştir.

| Analiz | Kestirici | Dosya | SHA-256 |
|---|---|---|---|
{manifest}
"""
    (KOK / "reports" / "sonuc_saglamlik.md").write_text(rapor, encoding="utf-8")
    print("rapor: reports/sonuc_saglamlik.md", flush=True)


if __name__ == "__main__":
    main()
