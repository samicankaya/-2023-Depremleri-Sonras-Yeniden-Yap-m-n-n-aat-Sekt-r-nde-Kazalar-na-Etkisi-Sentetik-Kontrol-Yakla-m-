"""İkincil sonuçlar: donör içi plasebo dağılımları, MDE ve ön dönem eğilim tanısı (tur 2b H2b-02, plan §8).

KÖR: sonuç dönemi plasebosu yalnız Donör-60 ile kurulur. Ön dönem eğilim tanısı deprem bölgesinin yalnız ön dönem
verisini kullanır (2017–2022; ölümde 2018 dahil). Çekilişler birincil analizle aynıdır (tohum 20230206).

Kullanım: python scripts/plasebo_ikincil.py [--cekilis 10000] [--surec 16]
Çıktı: data/interim/plasebo/ik_<ad>.npy, reports/guc_ikincil.md
"""

import argparse
import hashlib
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from deprem_isg import tahmin as T  # noqa: E402
from deprem_isg.paths import INTERIM, PROCESSED, REPORTS  # noqa: E402

CIKTI = INTERIM / "plasebo"
YIL_OLUM = (2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025)
ON_OLUM = (2017, 2018, 2019, 2020, 2021, 2022)

# ad: (sonuç, payda, model, yıllar, ön dönem yılları, açıklama)
SONUCLAR = {
    "olum_A": ("olum", "sigortali", "A", YIL_OLUM, ON_OLUM, "ölüm, A (Holm p kaynağı)"),
    "kaza_A": ("kaza", "sigortali", "A", None, T.ON_YILLAR, "tüm kazalar, A (raporlanır)"),
    "kaza_B": ("kaza", "sigortali", "B", None, T.ON_YILLAR, "tüm kazalar, B (Holm p kaynağı)"),
    "giggun_A": ("gig_gun", "kaza", "A", None, T.ON_YILLAR, "geçici iş göremezlik günü / kaza, A (raporlanır)"),
    "giggun_B": ("gig_gun", "kaza", "B", None, T.ON_YILLAR, "geçici iş göremezlik günü / kaza, B (Holm p; betimsel)"),
    "thetaW_A": ("kaza_g5p", "E_kaza_g5p_std", "A", None, T.ON_YILLAR, "θ_W, A (raporlanır)"),
    "thetaW_B": ("kaza_g5p", "E_kaza_g5p_std", "B", None, T.ON_YILLAR, "θ_W, B (Holm p kaynağı)"),
}
_D = None


def veri():
    p = pd.read_csv(PROCESSED / "panel_il_yil.csv")
    e = pd.read_csv(PROCESSED / "beklenen_std.csv")
    p = p.merge(e, on=["plaka", "yil"], how="left", validate="one_to_one")
    return p


def _baslat(d):
    global _D
    _D = d


def _sonra(arg):
    ad, grup = arg
    y, payda, model, yil, _, _ = SONUCLAR[ad]
    kw = {"yillar": yil} if yil else {}
    return T.imputasyon(_D, grup, sonuc=y, payda=payda, model=model, **kw).theta


def _egilim(d, grup, ad):
    y, payda, _, _, on, _ = SONUCLAR[ad]
    return T.olay_calismasi(d, grup, sonuc=y, payda=payda, model="B", yillar=on, sonra=(), kumeli_se=False).egilim


def _on(arg):
    ad, grup = arg
    return _egilim(_D, grup, ad)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cekilis", type=int, default=10000)
    ap.add_argument("--surec", type=int, default=16)
    a = ap.parse_args()
    p = veri()
    don = p[(p.deprem11 == 0) & (p.komsu1 == 0)].copy()
    assert don.plaka.nunique() == 60
    don_on = don[don.yil <= 2022]
    tr = sorted(p.loc[p.deprem11 == 1, "plaka"].unique())
    orn_on = p[((p.deprem11 == 1) | (p.komsu1 == 0)) & (p.yil <= 2022)]      # kör: yalnız ön dönem
    cek = T.plasebo_cekilisleri(don.plaka.unique(), 11, a.cekilis, tohum=T.TOHUM)
    ana = np.load(CIKTI / "cekilisler.npy")
    assert (ana[: len(cek)] == cek).all(), "çekilişler birincil analizle aynı değil"
    CIKTI.mkdir(parents=True, exist_ok=True)
    satir = []
    with ProcessPoolExecutor(max_workers=a.surec, initializer=_baslat, initargs=(don,)) as ex:
        for ad in SONUCLAR:
            v = np.fromiter(ex.map(_sonra, [(ad, c) for c in cek], chunksize=50), float, count=len(cek))
            np.save(CIKTI / f"ik_{ad}.npy", v)
            satir.append((ad, v))
            print(ad, f"sd={v.std(ddof=1):.4f}", flush=True)
    egi = []
    with ProcessPoolExecutor(max_workers=a.surec, initializer=_baslat, initargs=(don_on,)) as ex:
        for ad in ("olum_A", "kaza_B", "giggun_A", "thetaW_B"):
            e = _egilim(orn_on, tr, ad)
            pl = np.fromiter(ex.map(_on, [(ad, c) for c in cek], chunksize=50), float, count=len(cek))
            egi.append((ad, e, pl.mean(), pl.std(ddof=1), 100 * np.mean(pl < e)))
            print("eğilim", ad, round(e, 4), f"%{100 * np.mean(pl < e):.1f}", flush=True)

    f = lambda x, k=3: f"{x:.{k}f}".replace(".", ",")  # noqa: E731
    t1 = []
    for ad, v in satir:
        m = T.mde(v)
        t1.append(f"| `{ad}` | {SONUCLAR[ad][5]} | {f(v.mean())} | {f(m['sd'])} | {f(m['mde_pozitif'])} | {f(m['mde_negatif'])} |")
    t2 = [f"| `{SONUCLAR[ad][0]}` / {SONUCLAR[ad][1]} | {f(e, 4)} | {f(mu, 4)} ({f(sd, 4)}) | {f(yz, 1)} |"
          for ad, e, mu, sd, yz in egi]
    sha = "\n".join(f"- `ik_{ad}.npy`: `{hashlib.sha256((CIKTI / f'ik_{ad}.npy').read_bytes()).hexdigest()}`"
                    for ad in SONUCLAR)
    rapor = f"""# İkincil sonuçlar: güç ve ön dönem eğilim tanısı

> Tur 2b (H2b-02) gereği, **plan dondurulmadan önce** üretildi. Sonuç dönemi plasebosu yalnız Donör-60; ön dönem
> tanısı deprem bölgesinin yalnız 2022'ye kadarki verisi. Betik: `scripts/plasebo_ikincil.py`. Çekilişler birincil
> analizle aynı ({len(cek)} çekiliş, tohum {T.TOHUM}).

## Donör plasebo dağılımları ve MDE (log; iki yönlü α = 0,05, güç %80)

| Ad | Tanım | Ortalama | SD | MDE⁺ | MDE⁻ |
|---|---|---|---|---|---|
""" + "\n".join(t1) + """

## Deprem bölgesine özgü ön dönem doğrusal eğilimi (B modelinin eğilim katsayısı, yıl başına log)

| Sonuç / payda | Deprem bölgesi | Plasebo ort. (SD) | Yüzdelik |
|---|---|---|---|
""" + "\n".join(t2) + f"""

Ön dönem: ölümde 2017–2022 (2018 dahil), diğerlerinde 2017 + 2019–2022.

## Dağılım SHA-256
{sha}
"""
    (REPORTS / "guc_ikincil.md").write_text(rapor, encoding="utf-8")
    print("rapor: reports/guc_ikincil.md")


if __name__ == "__main__":
    main()
