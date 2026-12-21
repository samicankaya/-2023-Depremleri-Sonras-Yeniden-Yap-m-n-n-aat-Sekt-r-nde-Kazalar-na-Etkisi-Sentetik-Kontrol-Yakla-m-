"""ML karşı-olgusal modülü: sızıntı yok, bilinen etki geri kazanılır."""

import numpy as np
import pandas as pd
import pytest

from deprem_isg import ml

YIL = (2017, 2019, 2020, 2021, 2022, 2023, 2024, 2025)


def _panel(n=30, tedavi=6, etki=0.0, tohum=3):
    rng = np.random.default_rng(tohum)
    sat, sek, t17 = [], [], []
    for i in range(1, n + 1):
        a, sig0 = rng.normal(6.3, 0.3), rng.uniform(5e4, 5e5)
        for t in YIL:
            sig = sig0 * 1.03 ** (t - 2017)
            lr = a + 0.02 * (t - 2022) + rng.normal(0, 0.02) + (etki if (i <= tedavi and t >= 2024) else 0)
            sat.append(dict(plaka=i, yil=t, sigortali=sig, kaza_g5p=np.exp(lr) * sig / 1e5,
                            kaza=np.exp(lr + 1.3) * sig / 1e5, olum=rng.poisson(5), insaat_payi=0.1 + 0.001 * i,
                            sigortali_nufus=0.2, gsyh_kisi_pps=2e4))
            for g, pay in (("madencilik", .02), ("imalat", .3), ("ulastirma", .06), ("insaat", .1), ("diger", .52)):
                sek.append(dict(plaka=i, yil=t, grup=g, sigortali=sig * pay))
            t17.append(dict(plaka=i, yil=t, t17_zorunlu=sig, t17_stajyer=0.1 * sig, t17_cirak=0.02 * sig))
    return pd.DataFrame(sat), pd.DataFrame(sek), pd.DataFrame(t17)


def test_ozellikler_ref_sonrasini_kullanmaz():
    p, s, t = _panel()
    X1 = ml.ozellikler(p, s, t, 2022, (2017, 2019, 2020, 2021, 2022))
    q = p.copy()
    m = q.yil > 2022
    for c in ("kaza_g5p", "kaza", "olum", "sigortali", "insaat_payi"):
        q.loc[m, c] = q.loc[m, c] * 7
    s2, t2 = s.copy(), t.copy()
    s2.loc[s2.yil > 2022, "sigortali"] *= 7
    t2.loc[t2.yil > 2022, "t17_stajyer"] *= 7
    pd.testing.assert_frame_equal(X1, ml.ozellikler(q, s2, t2, 2022, (2017, 2019, 2020, 2021, 2022)))


@pytest.mark.parametrize("ad", ["ortalama", "lasso", "orman"])
def test_bilinen_etki(ad):
    for etki in (0.0, 0.2):
        p, s, t = _panel(etki=etki)
        iller = sorted(p.plaka.unique())
        V = ml.Veri(p, s, t, 2022, (2017, 2019, 2020, 2021, 2022), (2024, 2025), iller)
        th, _ = ml.theta_ml(V, ad, iller[6:], iller[:6])
        assert th == pytest.approx(etki, abs=0.03)
