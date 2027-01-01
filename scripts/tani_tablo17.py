"""Ön dönem tanısı (denetim tur 2, P2-11c / A-02): payda kapsamı ön dönem eğilimini ne kadar açıklıyor?

KÖR: yalnız 2019–2022 kullanılır (Tablo 1.7 2019'da başlar; 2023+ veri yüklenir ama hemen atılır).
İki payda karşılaştırılır: (a) zorunlu sigortalı (birincil), (b) zorunlu + stajyer-kursiyer + çırak (Tablo 1.7).
Her biri için deprem bölgesine özgü doğrusal eğilim (Poisson FE, il + yıl etkisi, D·(t−2022)) ve aynı eğilimin
Donör-60'tan 10.000 rastgele 11'li grupla kurulan plasebo dağılımındaki yüzdeliği raporlanır.

Kullanım: python scripts/tani_tablo17.py [--cekilis 10000]
"""

import argparse
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")
from deprem_isg import sektor as S  # noqa: E402
from deprem_isg import tahmin as T  # noqa: E402
from deprem_isg.paths import PROCESSED, REPORTS  # noqa: E402
from deprem_isg.sgk import ParseLog  # noqa: E402

ON = (2019, 2020, 2021, 2022)
SONUCLAR = ("kaza_g5p", "kaza", "olum")
_DON = None


def _eg(df, grup, y, payda):
    return T.olay_calismasi(df, grup, sonuc=y, payda=payda, model="B", yillar=ON, sonra=(), kumeli_se=False).egilim


def _baslat(don):
    global _DON
    _DON = don


def _is(arg):
    y, payda, grup = arg
    return _eg(_DON, grup, y, payda)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cekilis", type=int, default=10000)
    ap.add_argument("--surec", type=int, default=8)
    a = ap.parse_args()
    p = pd.read_csv(PROCESSED / "panel_il_yil.csv")
    p = p[p.yil.isin(ON)]                                   # kör: yalnız ön dönem
    log = ParseLog()
    t17 = pd.concat([S.parse_tablo17(y, log) for y in ON], ignore_index=True)
    assert (log.frame().sonuc == "GEÇTİ").all()
    d = p.merge(t17, on=["plaka", "yil"], validate="one_to_one")
    assert (d.t17_zorunlu == d.sigortali).all()
    d["sigortali_genis"] = d.sigortali + d.t17_stajyer + d.t17_cirak
    tr = sorted(d.loc[d.deprem11 == 1, "plaka"].unique())
    orn = d[(d.deprem11 == 1) | (d.komsu1 == 0)]
    don = d[(d.deprem11 == 0) & (d.komsu1 == 0)]
    cek = T.plasebo_cekilisleri(don.plaka.unique(), 11, a.cekilis, tohum=T.TOHUM)

    oran = d.assign(o=(d.t17_stajyer + d.t17_cirak) / d.sigortali)
    grp = np.where(oran.deprem11 == 1, "Deprem bölgesi", np.where(oran.komsu1 == 1, "Komşu-10", "Donör-60"))
    oran_t = oran.assign(g=grp).groupby(["g", "yil"]).apply(
        lambda x: (x.t17_stajyer.sum() + x.t17_cirak.sum()) / x.sigortali.sum() * 100, include_groups=False).unstack()

    from concurrent.futures import ProcessPoolExecutor
    ex = ProcessPoolExecutor(max_workers=a.surec, initializer=_baslat, initargs=(don,))
    satir = []
    for y in SONUCLAR:
        for payda, ad in (("sigortali", "zorunlu"), ("sigortali_genis", "zorunlu + stajyer + çırak")):
            e = _eg(orn, tr, y, payda)
            pl = np.fromiter(ex.map(_is, [(y, payda, c) for c in cek], chunksize=100), float, count=len(cek))
            yuzde = 100 * np.mean(pl < e)
            satir.append((y, ad, e, pl.mean(), pl.std(ddof=1), yuzde, (e - pl.mean()) / pl.std(ddof=1)))
            print(y, ad, round(e, 4), f"yüzdelik {yuzde:.1f}", flush=True)

    ex.shutdown()
    f = lambda x, k=3: f"{x:.{k}f}".replace(".", ",")  # noqa: E731
    tablo = "\n".join(f"| `{y}` | {ad} | {f(e)} | {f(m)} | {f(s)} | {f(yz, 1)} | {f(z, 2)} |"
                      for y, ad, e, m, s, yz, z in satir)
    ot = "\n".join(f"| {g} | " + " | ".join(f(oran_t.loc[g, yy], 1) for yy in ON) + " |"
                   for g in ("Deprem bölgesi", "Komşu-10", "Donör-60"))
    rapor = f"""# Ön dönem tanısı: payda kapsamı ve deprem bölgesi eğilimi (Tablo 1.7)

> Denetim tur 2 (P2-11c, A-02) gereği, **plan dondurulmadan önce** yapıldı. KÖR: yalnız 2019–2022 verisi
> kullanıldı; 2023 sonrası hiçbir hesaba girmedi. Betik: `scripts/tani_tablo17.py`.

## Soru
`kaza_g5p`'de deprem bölgesi depremden önce de donörlerden hızlı artıyordu. Bunun bir kısmı paydanın kapsamından mı
geliyor? Kaza sayısı stajyer/kursiyer ve çırakları içeriyor olabilir (SGK'dan doğrulanamadı), birincil payda
(zorunlu sigortalı) içermiyor. Bu grupların payı deprem bölgesinde daha hızlı arttıysa, birincil paydayla ölçülen hız
yapay olarak yükselir.

## Stajyer + çırak / zorunlu sigortalı (%)

| Grup | 2019 | 2020 | 2021 | 2022 |
|---|---|---|---|---|
{ot}

## Deprem bölgesine özgü doğrusal eğilim (log ölçek, yıl başına), 2019–2022

Model: Poisson FE, il ve yıl etkileri + D·(t − 2022); örnek deprem bölgesi + Donör-60. Plasebo: Donör-60'tan
{a.cekilis} rastgele 11'li grup (tohum {T.TOHUM}); yüzdelik = plasebo eğilimlerinin deprem bölgesi eğiliminden küçük olan payı.

| Sonuç | Payda | Deprem bölgesi eğilimi | Plasebo ort. | Plasebo SD | Yüzdelik | z |
|---|---|---|---|---|---|---|
{tablo}

## Okuma
- Geniş paydayla eğilimin küçülmesi, ön dönem eğiliminin ne kadarının payda kapsamından gelebileceğinin **üst
  sınırıdır** (kazaların bu grupları tamamen içerdiği varsayımı altında).
- 2017 bu tanıda yok (Tablo 1.7 2019'da başlar); ana ön dönem 2017 + 2019–2022'dir.
"""
    (REPORTS / "tani_tablo17.md").write_text(rapor, encoding="utf-8")
    print("rapor: reports/tani_tablo17.md")


if __name__ == "__main__":
    main()
