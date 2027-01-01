"""Donör içi plasebo dağılımları ve güç (MDE) — ön-analiz planı §5, dondurma öncesi.

KÖR: Yalnız Donör-60 (deprem11 == 0 ve komsu1 == 0) verisi yüklenir; gerçek tedavi illeri hiçbir hesaba girmez.
Her çekilişte Donör-60'tan 11 il sahte tedavi, kalan 49 il kontrol sayılır (tohum 20230206).

Kullanım: python scripts/plasebo_guc.py [--cekilis 10000] [--surec 8]
Çıktı: data/interim/plasebo/<tahminci>.npy, reports/guc_mde.md
"""

from __future__ import annotations

import argparse
import hashlib
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from deprem_isg import tahmin as T  # noqa: E402
from deprem_isg.paths import INTERIM, PROCESSED, REPORTS  # noqa: E402

PANEL = PROCESSED / "panel_il_yil.csv"
CIKTI = INTERIM / "plasebo"
N_TEDAVI = 11

TAHMINCILER = {
    "A_imp": "**A (birincil)** — Poisson imputasyon, eğilimsiz, taban 2022 (tedavi × ön dönem yıl kuklaları)",
    "B_imp": "**B (birincil)** — Poisson imputasyon, tedaviye özgü doğrusal eğilim yalnız ön dönemden",
    "C_agrega": "**C (eşlik eden)** — SDID, tedavi serisi agrega log(Σy/Σsigortalı), ζ N_tr = 11; 2023 dışarıda",
    "A_havuz": "karşılaştırma — havuzlanmış PPML olay çalışması (A'nın v0.1 tanımı)",
    "B_havuz": "karşılaştırma — havuzlanmış PPML, eğilim + sonra yıl kuklaları (B'nin v0.1 tanımı)",
    "A0_imp": "sağlamlık — imputasyon, taban ön dönem ortalaması",
    "C_ilort": "sağlamlık — SDID, tedavi serisi il log hızlarının ortalaması",
}

_D = None
_Y = None


def _donor_verisi():
    p = pd.read_csv(PANEL)
    d = p[(p["deprem11"] == 0) & (p["komsu1"] == 0)].copy()
    assert d["plaka"].nunique() == 60, "Donör-60 beklenen 60 il değil"
    assert (d["deprem11"] == 0).all()
    return d


def _baslat():
    global _D, _Y
    _D = _donor_verisi()
    _Y = T.log_hiz_matrisi(_D, yillar=T.ON_YILLAR + T.SONRA_YILLAR)


def _tek(args):
    ad, sahte = args
    if ad == "A_havuz":
        return T.olay_calismasi(_D, sahte, model="A", kumeli_se=False).theta
    if ad == "B_havuz":
        return T.olay_calismasi(_D, sahte, model="B", kumeli_se=False).theta
    if ad == "A_imp":
        return T.imputasyon(_D, sahte, model="A").theta
    if ad == "B_imp":
        return T.imputasyon(_D, sahte, model="B").theta
    if ad == "A0_imp":
        return T.imputasyon(_D, sahte, model="A0").theta
    if ad == "C_agrega":
        return T.sdid_agrega(_D, sahte).tau
    if ad == "C_ilort":
        return T.sdid(_Y, sahte).tau
    raise ValueError(ad)


def _v(x, k=3) -> str:
    return f"{x:.{k}f}".replace(".", ",")


def _md_tablo(df: pd.DataFrame) -> str:
    bas = "| | " + " | ".join(f"`{c}`" for c in df.columns) + " |"
    cizgi = "|---" * (len(df.columns) + 1) + "|"
    sat = [f"| `{i}` | " + " | ".join(f"{v:.2f}".replace(".", ",") for v in r) + " |" for i, r in df.iterrows()]
    return "\n".join([bas, cizgi] + sat)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cekilis", type=int, default=10000)
    ap.add_argument("--surec", type=int, default=8)
    ap.add_argument("--tahminci", nargs="*", default=list(TAHMINCILER))
    a = ap.parse_args()

    d = _donor_verisi()
    cek = T.plasebo_cekilisleri(d["plaka"].unique(), N_TEDAVI, a.cekilis, tohum=T.TOHUM)
    CIKTI.mkdir(parents=True, exist_ok=True)
    np.save(CIKTI / "cekilisler.npy", cek)
    panel_sha = hashlib.sha256(PANEL.read_bytes().replace(b"\r\n", b"\n")).hexdigest()

    sonuc = {}
    with ProcessPoolExecutor(max_workers=a.surec, initializer=_baslat) as ex:
        for ad in a.tahminci:
            t0 = time.time()
            v = np.fromiter(ex.map(_tek, [(ad, c) for c in cek], chunksize=50), float, count=len(cek))
            np.save(CIKTI / f"{ad}.npy", v)
            sonuc[ad] = v
            print(f"{ad}: {len(v)} çekiliş, {time.time() - t0:.0f} s, sd={v.std(ddof=1):.4f}", flush=True)

    # tüm tahminciler için (önceden kaydedilmiş olanlar dahil) rapor
    for ad in TAHMINCILER:
        f = CIKTI / f"{ad}.npy"
        if ad not in sonuc and f.exists():
            sonuc[ad] = np.load(f)
    satir = []
    for ad, v in sonuc.items():
        m = T.mde(v)
        pct = lambda x: f"%{100 * (np.exp(x) - 1):.1f}".replace(".", ",")  # noqa: E731
        num = lambda x: f"{x:.3f}".replace(".", ",")  # noqa: E731
        satir.append(f"| `{ad}` | {len(v)} | {num(m['ortalama'])} | {num(m['sd'])} | {num(m['kritik'])} | "
                     f"{num(m['mde_pozitif'])} ({pct(m['mde_pozitif'])}) | "
                     f"{num(m['mde_negatif'])} (−%{f'{100 * (1 - np.exp(-m["mde_negatif"])):.1f}'.replace('.', ',')}) | {num(m['mde_normal'])} |")
    # birleşik kural A ∧ B (plan v0.2): ikisi de aynı yönde reddeder; aynı çekilişlerde eşli dağılım
    birlesik = ""
    if "A_imp" in sonuc and "B_imp" in sonuc:
        a, b = sonuc["A_imp"], sonuc["B_imp"]
        qa, qb = np.quantile(a, [0.025, 0.975]), np.quantile(b, [0.025, 0.975])
        boyut = float(np.mean(((a > qa[1]) & (b > qb[1])) | ((a < qa[0]) & (b < qb[0]))))
        izgara = np.round(np.arange(0.0, 0.40001, 0.002), 3)
        guc = [float(np.mean((a + t > qa[1]) & (b + t > qb[1]))) for t in izgara]
        mde_ab = next((t for t, g in zip(izgara, guc) if g >= 0.8), float("nan"))
        secili = [0.05, 0.08, 0.10, 0.12, 0.15]
        gtab = " | ".join(f"{100 * guc[list(izgara).index(t)]:.0f}" for t in secili)
        kor = pd.DataFrame(sonuc).corr().round(2)
        birlesik = f"""
## Birleşik karar kuralı: A ∧ B

- Sıfır altında boyut (ikisi aynı yönde %5 düzeyinde reddeder): **{_v(boyut, 4)}**.
- %80 güçle MDE (pozitif): **{_v(mde_ab)}** log (%{_v(100 * (np.exp(mde_ab) - 1), 1)}).
- Güç (%), pozitif sabit etki τ = {"; ".join(_v(t, 2) for t in secili)} → {gtab}.
- corr(A, B) = {_v(np.corrcoef(a, b)[0, 1], 2)}.

### Plasebo dağılımları arası korelasyon

{_md_tablo(kor)}
"""
    rapor = f"""# Güç analizi: donör içi plasebo dağılımları ve en küçük saptanabilir etki (MDE)

> Ön-analiz planı §5 için, **plan dondurulmadan önce** üretildi. KÖR: yalnız Donör-60 verisi kullanıldı; gerçek
> tedavi illeri (deprem bölgesi) hiçbir hesaba girmedi. Betik: `scripts/plasebo_guc.py`.

- Panel SHA-256 (LF): `{panel_sha}`
- Sonuç: `kaza_g5p` (5+ gün iş göremezlikli kaza), payda `sigortali`; ön dönem 2017 + 2019–2022, sonra 2024–2025.
- Çekiliş: Donör-60'tan {N_TEDAVI}'lik sahte tedavi grupları, kalan 49 il kontrol; tohum {T.TOHUM}.
- MDE: iki yönlü α = 0,05, güç %80, sabit kayma modeli; MDE⁺ = q₀,₉₇₅ − q₀,₂₀, MDE⁻ = q₀,₈₀ − q₀,₀₂₅
  (`tahmin.mde`); log ölçek, parantezde yüzde.

## Tahminciler

""" + "\n".join(f"- `{k}`: {v}" for k, v in TAHMINCILER.items()) + """

## Sonuçlar

| Tahminci | Çekiliş | Ortalama | SD | Kritik (üst, q₀,₉₇₅) | MDE (+) | MDE (−) | MDE normal yaklaşım |
|---|---|---|---|---|---|---|---|
""" + "\n".join(satir) + """

""" + birlesik + """
## Okuma notu

- MDE, plasebo dağılımının genişliğinden gelir. Donör içi plasebo, gerçek tedavi grubunun (daha büyük iller, farklı
  bölge) belirsizliğini tam yansıtmayabilir; değiştirilebilirlik varsayımı denetim tur 2'de ele alınır.
- Bu tablodaki sayılar etki tahmini değildir; yalnız tasarımın hangi büyüklükte bir etkiyi yakalayabileceğini gösterir.
"""
    (REPORTS / "guc_mde.md").write_text(rapor, encoding="utf-8")
    print("rapor yazıldı: reports/guc_mde.md")


if __name__ == "__main__":
    main()
