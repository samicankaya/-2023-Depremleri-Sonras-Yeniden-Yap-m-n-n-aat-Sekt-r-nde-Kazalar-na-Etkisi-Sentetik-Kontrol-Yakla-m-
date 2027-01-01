"""Faz 2 — birincil ve ikincil tahmin (dondurulmuş ön-analiz planı v1, §2–§8).

Dondurma koruması: plan dosyası, plan SHA'sı, panel SHA'sı ve plan §14'teki her plasebo dağılımının SHA'sı
tutmazsa betik çalışmayı reddeder. Plasebo dağılımları dondurma öncesi üretilmiş olanlardır (yeniden hesaplanmaz);
yalnız ön dönem eğilim yüzdeliği (§5) birincil 10.000 çekilişle burada hesaplanır.

Kullanım: python scripts/tahmin.py [--surec 16]
Çıktı: reports/sonuc_birincil.md, reports/sonuc_birincil.json
Heterojenlik (§9) ve sağlamlık (§10) ayrı betikte.
"""

import argparse
import hashlib
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))
from deprem_isg import tahmin as T  # noqa: E402

PLAN = KOK / "docs" / "on_analiz_plani_v1.md"
PLAN_SHA_DOSYA = KOK / "docs" / "on_analiz_plani_v1.sha256"
PLAN_SHA = "9f13c082c3892cee4fa24dea5d32cebfbdcf242e24c8fe410e0c223c2593c219"
PANEL = KOK / "data" / "processed" / "panel_il_yil.csv"
PANEL_SHA = "d6325c2cbf0652f792782548d501625700cd5323859014f31c9822969c930d5a"
PLASEBO = KOK / "data" / "interim" / "plasebo"
SD_KATSAYI = 11.3                       # §7 b(M) = 11,3·M
M_IZGARA = (0.0, 0.005, 0.01, 0.02)
YIL_OLUM = (2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025)
ALFA = 0.05

# §8: (etiket, sonuç, payda, Holm kestiricisi, diğer kestirici, yıllar, Holm plasebosu, diğer plasebo)
IKINCIL = [
    ("olum", "olum", "sigortali", "A", "B", YIL_OLUM, "ik_olum_A", None),
    ("kaza", "kaza", "sigortali", "B", "A", None, "ik_kaza_B", "ik_kaza_A"),
    ("gig_gun", "gig_gun", "kaza", "B", "A", None, "ik_giggun_B", "ik_giggun_A"),
    ("θ_W", "kaza_g5p", "E_kaza_g5p_std", "B", "A", None, "ik_thetaW_B", "ik_thetaW_A"),
]


def _sha_lf(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def dondurma_korumasi() -> str:
    if not PLAN.exists():
        sys.exit("RET: dondurulmuş plan yok (docs/on_analiz_plani_v1.md)")
    h = _sha_lf(PLAN)
    kayit = PLAN_SHA_DOSYA.read_text(encoding="utf-8").split()[0]
    if not (h == kayit == PLAN_SHA):
        sys.exit(f"RET: plan SHA uyuşmuyor ({h[:12]}… / {kayit[:12]}… / {PLAN_SHA[:12]}…)")
    if _sha_lf(PANEL) != PANEL_SHA:
        sys.exit("RET: panel SHA uyuşmuyor")
    beklenen = dict(re.findall(r"- `([\w]+\.npy)`: `([0-9a-f]{64})`", PLAN.read_text(encoding="utf-8")))
    assert len(beklenen) == 15, len(beklenen)
    for ad, sha in beklenen.items():
        if hashlib.sha256((PLASEBO / ad).read_bytes()).hexdigest() != sha:
            sys.exit(f"RET: plasebo dağılımı değişmiş: {ad}")
    return h


def veri() -> pd.DataFrame:
    p = pd.read_csv(PANEL)
    e = pd.read_csv(KOK / "data" / "processed" / "beklenen_std.csv")
    return p.merge(e, on=["plaka", "yil"], how="left", validate="one_to_one")


_D = None


def _baslat(d):
    global _D
    _D = d


def _egilim(grup):
    return T.olay_calismasi(_D, grup, model="B", yillar=T.ON_YILLAR, sonra=(), kumeli_se=False).egilim


def _imp_A(grup):
    return T.imputasyon(_D, grup, model="A").theta


def _imp_B(grup):
    return T.imputasyon(_D, grup, model="B").theta


def _sdid(grup):
    return T.sdid_agrega(_D, grup).tau


def ri_ozet(theta: float, plasebo: np.ndarray) -> dict:
    lo, hi = T.ri_aralik_kayma(theta, plasebo, ALFA)
    return {"theta": theta, "p": T.ri_p(theta, plasebo), "alt": lo, "ust": hi,
            "yuzdelik": float(100 * np.mean(plasebo < theta)), "R": int(len(plasebo))}


def karar(a: dict, b: dict) -> tuple[int, str]:
    ayni = np.sign(a["theta"]) == np.sign(b["theta"])
    ra, rb = a["p"] <= ALFA, b["p"] <= ALFA       # §4.2: p belirleyici (aralıkla denk)
    if not ayni:
        return 4, "Ön dönem eğilim varsayımına bağlı, belirsiz"
    if ra and rb:
        return 1, "Etki var (ön dönem eğilim varsayımına sağlam)"
    if ra or rb:
        return 2, f"Yön tutarlı; kanıt eğilim varsayımına bağlı (anlamlı olan: {'A' if ra else 'B'})"
    return 3, "Etki saptanamadı"


def m_yildiz(b: dict) -> float:
    """B'nin aralığı b(M) = 11,3·M kadar genişletildiğinde 0'ı içermeye başladığı M (aralık zaten 0'ı içeriyorsa 0)."""
    if b["alt"] > 0:
        return b["alt"] / SD_KATSAYI
    if b["ust"] < 0:
        return -b["ust"] / SD_KATSAYI
    return 0.0


def holm(p: dict) -> dict:
    ad = sorted(p, key=p.get)
    m, en, out = len(ad), 0.0, {}
    for i, k in enumerate(ad):
        en = max(en, min(1.0, (m - i) * p[k]))
        out[k] = en
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--surec", type=int, default=16)
    ap.add_argument("--kuru", action="store_true",
                    help="kuru çalıştırma: Deprem bölgesi yerine donörlerden sahte 11 il (son çekiliş); gerçek tedavi verisi "
                         "kullanılmaz, çıktı reports/ yerine geçici klasöre")
    ap.add_argument("--cikti", default=None, help="kuru çalıştırmada çıktı klasörü")
    a = ap.parse_args()
    plan_sha = dondurma_korumasi()
    print("dondurma koruması: tamam", flush=True)

    p = veri()
    cek = np.load(PLASEBO / "cekilisler.npy")
    cikti = KOK / "reports"
    if a.kuru:   # KÖR: gerçek tedavi illeri veriden atılır, sahte grup "deprem11" olur
        p = p[(p.deprem11 == 0) & (p.komsu1 == 0)].copy()
        sahte = set(cek[-1].tolist())
        p["deprem11"] = p.plaka.isin(sahte).astype(int)
        cek = cek[:-1]
        cek = cek[[not (set(c.tolist()) & sahte) for c in cek]][:2000]   # sahte gruptan ayrık çekilişler (49'dan 11)
        cikti = Path(a.cikti)
        cikti.mkdir(parents=True, exist_ok=True)
    orn = p[(p.deprem11 == 1) | (p.komsu1 == 0)].copy()
    tr = sorted(p.loc[p.deprem11 == 1, "plaka"].unique())
    assert len(tr) == 11
    assert orn.plaka.nunique() == (60 if a.kuru else 71)
    don = orn[orn.deprem11 == 0]
    pl = {k: np.load(PLASEBO / f"{k}.npy") for k in ("A_imp", "B_imp", "C_agrega")}
    if a.kuru:   # kuru çalıştırmada plasebo, sahte grubu içermeyen çekilişlerle yeniden kurulur (yaklaşık; yalnız akış testi)
        with ProcessPoolExecutor(max_workers=a.surec, initializer=_baslat, initargs=(don,)) as ex:
            pl = {"A_imp": np.fromiter(ex.map(_imp_A, list(cek), chunksize=20), float),
                  "B_imp": np.fromiter(ex.map(_imp_B, list(cek), chunksize=20), float),
                  "C_agrega": np.fromiter(ex.map(_sdid, list(cek[:300]), chunksize=10), float)}

    # ---------------------------------------------------------------- birincil (§4)
    A = T.imputasyon(orn, tr, model="A")
    B = T.imputasyon(orn, tr, model="B")
    C = T.sdid_agrega(orn, tr)
    ra, rb, rc = ri_ozet(A.theta, pl["A_imp"]), ri_ozet(B.theta, pl["B_imp"]), ri_ozet(C.tau, pl["C_agrega"])
    durum, cumle = karar(ra, rb)
    mstar = m_yildiz(rb)
    sd_tablo = [(M, rb["alt"] - SD_KATSAYI * M, rb["ust"] + SD_KATSAYI * M) for M in M_IZGARA]
    print(f"A {A.theta:+.4f} p={ra['p']:.4f} | B {B.theta:+.4f} p={rb['p']:.4f} | C {C.tau:+.4f} → durum {durum}",
          flush=True)

    # koşullu RI (§5)
    on = orn[orn.yil.isin(T.ON_YILLAR)]
    T11 = on.loc[on.deprem11 == 1, "kaza_g5p"].sum()
    top = on[on.deprem11 == 0].groupby("plaka").kaza_g5p.sum()
    s = np.array([top[list(c)].sum() for c in cek])
    maske = (s >= 0.5 * T11) & (s <= 1.5 * T11)
    assert a.kuru or maske.sum() == 2963, maske.sum()
    kos = {k: ri_ozet(v.theta, pl[n][maske]) for k, v, n in (("A", A, "A_imp"), ("B", B, "B_imp"))}

    # ön dönem eğilim yüzdeliği (§5): B eğilim katsayısı, ana ön dönem, 10.000 çekiliş
    e11 = T.olay_calismasi(orn[orn.yil.isin(T.ON_YILLAR)], tr, model="B", yillar=T.ON_YILLAR, sonra=(),
                           kumeli_se=False).egilim
    with ProcessPoolExecutor(max_workers=a.surec, initializer=_baslat, initargs=(don[don.yil.isin(T.ON_YILLAR)],)) as ex:
        eg_pl = np.fromiter(ex.map(_egilim, list(cek), chunksize=50), float, count=len(cek))
    eg_yz = float(100 * np.mean(eg_pl < e11))
    print(f"ön dönem eğilimi {e11:.4f}, yüzdelik {eg_yz:.2f}", flush=True)

    # destekleyici: havuzlanmış PPML olay çalışması, il kümeli SE (§4.1, §5)
    olay = T.olay_calismasi(orn, tr, model="A", kumeli_se=True)

    # SDID ağırlıkları (§4.3)
    om = C.omega.sort_values(ascending=False)
    # §4.3: ağırlıklı ön dönem farkının eğilimi (deprem bölgesi agrega log hızı − Σω·donör log hızı), yıl başına
    on_ = orn[orn.yil.isin(T.ON_YILLAR)]
    ag = on_[on_.deprem11 == 1].groupby("yil")[["kaza_g5p", "sigortali"]].sum()
    ag = np.log(ag.kaza_g5p / ag.sigortali * 1e5)
    Yd = T.log_hiz_matrisi(on_[on_.deprem11 == 0])
    fark = ag - (C.omega.reindex(Yd.index).to_numpy()[:, None] * Yd.to_numpy()).sum(0)
    sdid_on_egilim = float(np.polyfit(np.array(fark.index, float), fark.to_numpy(), 1)[0])
    etkin_n = float(1 / np.sum(C.omega.to_numpy() ** 2))
    ilad = p.drop_duplicates("plaka").set_index("plaka")["il"]

    # ---------------------------------------------------------------- ikincil (§8)
    ik, holm_p = [], {}
    for etk, y, payda, hk, dk, yil, hpl, dpl in IKINCIL:
        kw = {"yillar": yil} if yil else {}
        h = T.imputasyon(orn, tr, sonuc=y, payda=payda, model=hk, **kw)
        hpl_ = np.load(PLASEBO / f"{hpl}.npy")
        dpl_ = np.load(PLASEBO / f"{dpl}.npy") if dpl else None
        if a.kuru:   # akış testi: dondurulmuş dağılımın ilk çekilişleri (sahte grupla örtüşebilir; yaklaşık)
            hpl_, dpl_ = hpl_[:2000], (dpl_[:2000] if dpl_ is not None else None)
        hr = ri_ozet(h.theta, hpl_)
        d_ = T.imputasyon(orn, tr, sonuc=y, payda=payda, model=dk, **kw)
        dr = ri_ozet(d_.theta, dpl_) if dpl else {"theta": d_.theta}
        holm_p[etk] = hr["p"]
        ik.append({"sonuc": etk, "holm_kestirici": hk, "holm": hr, "diger_kestirici": dk, "diger": dr,
                   "theta_2023": {hk: h.beta.get(2023), dk: d_.beta.get(2023)}})
    hp = holm(holm_p)
    for r in ik:
        r["holm_p"] = hp[r["sonuc"]]
    print("ikincil:", {r["sonuc"]: (round(r["holm"]["theta"], 4), round(r["holm_p"], 4)) for r in ik}, flush=True)

    # ---------------------------------------------------------------- çıktı
    js = {
        "plan_sha256": plan_sha, "panel_sha256": PANEL_SHA,
        "birincil": {"A": {**ra, "beta": A.beta}, "B": {**rb, "beta": B.beta, "egilim": B.egilim},
                     "C": {**rc, "omega": C.omega.to_dict(), "lambda": C.lam.to_dict(), "etkin_n": etkin_n,
                           "agirlikli_on_donem_fark_egilimi": sdid_on_egilim},
                     "karar_durumu": durum, "karar_cumlesi": cumle, "M_yildiz": mstar,
                     "SD_tablo": sd_tablo, "kosullu_RI": kos, "kosullu_R": int(maske.sum()),
                     "on_donem_egilimi": e11, "on_donem_egilim_yuzdelik": eg_yz,
                     "olay_calismasi": {"beta": olay.beta, "se": olay.se}},
        "ikincil": ik,
    }
    (cikti / "sonuc_birincil.json").write_text(
        json.dumps(js, ensure_ascii=False, indent=1, default=lambda o: int(o) if isinstance(o, np.integer) else str(o)),
        encoding="utf-8")

    f = lambda x, k=3: "—" if x is None else f"{x:+.{k}f}".replace(".", ",").replace("+", "+").replace("-", "−")  # noqa
    u = lambda x, k=3: f"{x:.{k}f}".replace(".", ",")  # noqa: E731
    yz = lambda x: ("+" if x >= 0 else "−") + f"%{abs(100 * (np.exp(x) - 1)):.1f}".replace(".", ",")  # noqa: E731
    ar = lambda r: f"[{f(r['alt'])}; {f(r['ust'])}]"  # noqa: E731
    pv = lambda x: u(x, 4)  # noqa: E731

    sat = lambda ad, r, etiket: (f"| {ad} | **{f(r['theta'])}** ({yz(r['theta'])}) | {ar(r)} | {pv(r['p'])} | "
                                 f"{u(r['yuzdelik'], 1)} | {etiket} |")
    tab_olay = "\n".join(f"| {k} | {f(olay.beta[k])} | {u(olay.se.get(k, float('nan')))} |" if k in olay.beta
                         else f"| {k} | 0 (taban) | — |" for k in sorted(set(olay.beta) | {T.REF_YIL}))
    tab_ik = "\n".join(
        f"| {r['sonuc']} | {r['holm_kestirici']} | {f(r['holm']['theta'])} ({yz(r['holm']['theta'])}) | {ar(r['holm'])} | "
        f"{pv(r['holm']['p'])} | **{pv(r['holm_p'])}** | {r['diger_kestirici']}: {f(r['diger']['theta'])}"
        + (f" (p {pv(r['diger']['p'])})" if 'p' in r['diger'] else " (plasebo önceden üretilmedi)") + " |"
        for r in ik)
    tab_sd = "\n".join(f"| {u(M)} | [{f(lo)}; {f(hi)}] | {'evet' if lo <= 0 <= hi else 'hayır'} |" for M, lo, hi in sd_tablo)
    tab_om = "\n".join(f"| {ilad[k]} | {u(v)} |" for k, v in om.head(10).items())
    tab_lam = " · ".join(f"{k}: {u(v)}" for k, v in C.lam.items())

    rapor = f"""# Birincil ve ikincil sonuçlar (dondurulmuş plan v1)

> Plan: `docs/on_analiz_plani_v1.md`, SHA-256 `{plan_sha}` (etiket `plan-v1`). Panel SHA `{PANEL_SHA[:16]}…`.
> Plasebo dağılımları dondurma öncesi üretilmiş olanlardır (SHA'ları plan §14 ile doğrulandı). Betik
> `scripts/tahmin.py`. Örneklem: Deprem bölgesi + Donör-60 ({orn.plaka.nunique()} il). Ölçek: log oran; parantezde e^θ − 1.

## 1. Birincil sonuç: ciddi iş kazası (`kaza_g5p`), θ_T = 2024–25 ortalaması

| Kestirici | θ_T | %95 RI aralığı | RI p | Plasebo yüzdeliği | Not |
|---|---|---|---|---|---|
{sat("**A** (imputasyon, taban 2022)", ra, "paralel eğilim varsayımı altında (§5)")}
{sat("**B** (imputasyon, doğrusal eğilim)", rb, "eğilim yalnız ön dönemden")}
{sat("C (SDID agrega; eşlik eden)", rc, "karar kuralı dışında; corr(A, C) = 0,89")}

**Karar kuralı (§4.2): durum ({durum}) — "{cumle}".**

- Yıllara göre: A 2023 {f(A.beta[2023])}, 2024 {f(A.beta[2024])}, 2025 {f(A.beta[2025])}; B 2023 {f(B.beta[2023])},
  2024 {f(B.beta[2024])}, 2025 {f(B.beta[2025])}. 2023 (akut faz) "deprem + bildirim kesintisi" olarak etiketlidir,
  hipoteze girmez.
- B'nin tahmin ettiği deprem bölgesine özgü ön dönem eğilimi: {f(B.egilim, 4)} log/yıl.
- Deprem bölgesinin ön dönem eğiliminin donör plasebo dağılımındaki yüzdeliği (B eğilim katsayısı, ana ön dönem,
  10.000 çekiliş): **{f(e11, 4)}, %{u(eg_yz, 2)}**.
- Güç hatırlatması (§6): A ∧ B kuralının %80 güçle saptayabildiği en küçük artış 0,114 log (%12,1).

### 1.1 Ön dönem eğilimine duyarlılık (Δ^SD basitleştirilmiş sınır, §7; b(M) = 11,3·M)

| M (log/yıl²) | B'nin genişletilmiş aralığı | 0'ı içeriyor mu |
|---|---|---|
{tab_sd}

M* = **{u(mstar, 4)}** (B'nin aralığının 0'ı içermeye başladığı M; aralık zaten 0'ı içeriyorsa 0).

### 1.2 Koşullu RI (§5; ön dönem toplamı deprem bölgesinin %50–150'si olan {int(maske.sum())} çekiliş)

| Kestirici | θ_T | %95 RI aralığı | RI p |
|---|---|---|---|
| A | {f(kos['A']['theta'])} | {ar(kos['A'])} | {pv(kos['A']['p'])} |
| B | {f(kos['B']['theta'])} | {ar(kos['B'])} | {pv(kos['B']['p'])} |

Karar tablosunu değiştirmez.

### 1.3 Destekleyici: havuzlanmış PPML olay çalışması (A, taban 2022; il kümeli SE, G/(G−1); 11 tedavi kümesiyle aşağı yanlı)

| Yıl | β | SE |
|---|---|---|
{tab_olay}

İmputasyon A ile havuzlanmış PPML farkı (§4.1): θ_T {f(A.theta - (olay.beta[2024] + olay.beta[2025]) / 2, 4)}; 2024
{f(A.beta[2024] - olay.beta[2024], 4)}, 2025 {f(A.beta[2025] - olay.beta[2025], 4)}.

### 1.4 SDID ağırlıkları (§4.3)

Zaman ağırlıkları: {tab_lam}. Birim ağırlıklarının etkin sayısı 1/Σω² = {u(etkin_n, 1)} (60 donör).
Ağırlıklı ön dönem farkının (deprem bölgesi − Σω·donör, log hız) eğilimi: **{f(sdid_on_egilim, 4)} log/yıl**; zaman
ağırlıkları 2022'de toplandığından C bu eğilimi düzeltmez (§4.3).

| En büyük 10 donör | ω |
|---|---|
{tab_om}

## 2. İkincil sonuçlar (§8; Holm, m = 4)

| Sonuç | Holm kestiricisi | θ_T | %95 RI aralığı | RI p | **Holm p** | Diğer kestirici (Holm dışı) |
|---|---|---|---|---|---|---|
{tab_ik}

- Kompozisyon kanalı (betimsel, §2): θ_T − θ_W = A {f(ra['theta'] - ik[3]['diger']['theta'])}, B {f(rb['theta'] - ik[3]['holm']['theta'])}.
- `olum`'da yıl kümesi 2017–2025 (2018 dahil); diğerlerinde 2017 + 2019–2025. `gig_gun` betimseldir (payda `kaza`
  sonuçtan etkilenir). θ_W, sektör yapısı sabit tutulmuş risk etkisidir; θ_T − θ_W kompozisyon kanalının betimsel
  ölçüsüdür.

## 3. Okuma notları

- Sonuç cümlesi plan §4.2 tablosundan mekanik olarak gelir. Yorum bu sayfada yapılmaz; heterojenlik (§9),
  sağlamlık (§10) ve il bazında betimsel tablo `reports/sonuc_saglamlik.md`'de.
- A'nın aralığı paralel eğilim varsayımı altındadır; deprem bölgesinin ön dönem eğilimi plasebo dağılımının %99,9
  yüzdeliğindedir (§5). B'nin doğrusal dışdeğerleme varsayımı ön dönem verisiyle doğrulanamaz.
- Plasebo dağılımı 49 kontrolle kurulur, gerçek analiz 60 kontrolle yapılır (§5).
- İkincillerde: ölüm için güç düşüktür (MDE⁺ ≈ %36); `kaza` bildirim değişimine duyarlıdır; θ_W'de inşaat λ'sı
  2024'te NACE Rev.2.1 geçişi nedeniyle ≈ %1 aşağı yanlı olabilir (§2, §8). Holm sonrası anlamlı ikincil yoktur.
- Plandan sapma: `docs/sapmalar.md`.
"""
    if a.kuru:
        rapor = "# KURU ÇALIŞTIRMA — SAHTE TEDAVİ GRUBU (donörlerden 11 il); gerçek sonuç DEĞİLDİR\n\n" + rapor
    (cikti / "sonuc_birincil.md").write_text(rapor, encoding="utf-8")
    print(f"rapor: {cikti / 'sonuc_birincil.md'}", flush=True)


if __name__ == "__main__":
    main()
