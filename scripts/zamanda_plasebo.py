"""Zamanda plasebo (denetim tur 2, P2-14): sahte tedavi yılı 2021.

KÖR: yalnız 2017–2022 verisi yüklenir (2018 hariç). Sahte ön dönem 2017, 2019, 2020 (taban 2020); sahte sonra
dönem 2021–2022. Gerçek etki yokken A ve C'nin deprem bölgesi için ne verdiği ve bunun donör plasebo dağılımındaki yeri
raporlanır. B yalnız betimsel (3 ön dönem noktasından eğilim).

Kullanım: python scripts/zamanda_plasebo.py [--cekilis 10000] [--cekilis-c 2000] [--surec 8]
"""

import argparse
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from deprem_isg import tahmin as T  # noqa: E402
from deprem_isg.paths import PROCESSED, REPORTS  # noqa: E402

YIL = (2017, 2019, 2020, 2021, 2022)
REF = 2020
SAHTE_ON = (2017, 2019, 2020)
SAHTE_SONRA = (2021, 2022)
_DON = None


def tahmin(d, grup, ad):
    if ad == "A":
        return T.imputasyon(d, grup, model="A", yillar=YIL, ref=REF, sonra=SAHTE_SONRA).theta
    if ad == "B":
        return T.imputasyon(d, grup, model="B", yillar=YIL, ref=REF, sonra=SAHTE_SONRA).theta
    if ad == "C":
        return T.sdid_agrega(d, grup, on_yillar=SAHTE_ON, sonra_yillar=SAHTE_SONRA).tau
    raise ValueError(ad)


def _baslat(don):
    global _DON
    _DON = don


def _is(arg):
    ad, grup = arg
    return tahmin(_DON, grup, ad)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cekilis", type=int, default=10000)
    ap.add_argument("--cekilis-c", type=int, default=2000)
    ap.add_argument("--surec", type=int, default=8)
    a = ap.parse_args()
    p = pd.read_csv(PROCESSED / "panel_il_yil.csv")
    p = p[p.yil.isin(YIL)]                                  # kör: 2022 sonrası hiç yüklenmez
    assert p.yil.max() == 2022
    orn = p[(p.deprem11 == 1) | (p.komsu1 == 0)]
    don = p[(p.deprem11 == 0) & (p.komsu1 == 0)]
    tr = sorted(p.loc[p.deprem11 == 1, "plaka"].unique())
    cek = T.plasebo_cekilisleri(don.plaka.unique(), 11, a.cekilis, tohum=T.TOHUM)
    satir = []
    with ProcessPoolExecutor(max_workers=a.surec, initializer=_baslat, initargs=(don,)) as ex:
        for ad in ("A", "B", "C"):
            c = cek if ad != "C" else cek[: a.cekilis_c]
            th = tahmin(orn, tr, ad)
            pl = np.fromiter(ex.map(_is, [(ad, g) for g in c], chunksize=50), float, count=len(c))
            p_ri = T.ri_p(th, pl)
            lo, hi = T.ri_aralik_kayma(th, pl)
            satir.append((ad, th, len(c), pl.std(ddof=1), 100 * np.mean(pl < th), p_ri, lo, hi))
            print(ad, round(th, 4), f"p={p_ri:.4f}", flush=True)
    f = lambda x, k=3: f"{x:.{k}f}".replace(".", ",")  # noqa: E731
    tablo = "\n".join(f"| {ad} | {f(th)} | {n} | {f(s)} | {f(yz, 1)} | {f(pr, 4)} | [{f(lo)}; {f(hi)}] |"
                      for ad, th, n, s, yz, pr, lo, hi in satir)
    rapor = f"""# Zamanda plasebo: sahte tedavi yılı 2021

> Denetim tur 2 (P2-14). **Plan dondurulmadan önce**, yalnız 2017–2022 verisiyle (2018 hariç) yapıldı; 2023 ve
> sonrası yüklenmedi. Betik: `scripts/zamanda_plasebo.py`.

- Sahte ön dönem 2017, 2019, 2020 (A'da taban 2020); sahte sonra dönem 2021–2022; θ = 2021–22 ortalaması.
- Kestiriciler plan v0.2 ile aynı: A ve B Poisson imputasyon, C SDID (agrega tedavi serisi).
- RI: Donör-60'tan 11'li çekilişler (tohum {T.TOHUM}); C için çekiliş sayısı süre nedeniyle daha az.
- Gerçek bir etki beklenmez. Anlamlı bir θ, ön dönem eğiliminin kestiriciye sızdığını gösterir.

| Kestirici | Deprem bölgesi θ (sahte) | Çekiliş | Plasebo SD | Yüzdelik | RI p | %95 RI aralığı |
|---|---|---|---|---|---|---|
{tablo}

## Okuma
- B yalnız 3 ön dönem noktasından eğilim kurar; betimsel.
"""
    (REPORTS / "zamanda_plasebo.md").write_text(rapor, encoding="utf-8")
    print("rapor: reports/zamanda_plasebo.md")


if __name__ == "__main__":
    main()
