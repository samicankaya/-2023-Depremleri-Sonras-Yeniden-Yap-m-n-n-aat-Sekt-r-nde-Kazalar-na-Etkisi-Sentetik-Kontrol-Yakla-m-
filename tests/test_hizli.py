"""Hızlı imputasyon yolu (`hizli.imputasyon_hizli`) referans uygulamayla (`tahmin.imputasyon`) aynı θ'yı vermeli."""

import numpy as np
import pandas as pd
import pytest

from deprem_isg import hizli as H
from deprem_isg import tahmin as T
from test_tahmin import benzetim_paneli


@pytest.mark.parametrize("model", ["A", "B"])
@pytest.mark.parametrize("ayar", [
    {},
    {"yillar": (2016, 2017, 2019, 2020, 2021, 2022, 2023, 2024, 2025)},
    {"yillar": (2017, 2019, 2020, 2021, 2022, 2023, 2024), "sonra": (2024,)},
    {"yillar": (2019, 2020, 2021, 2022, 2023, 2024, 2025)},
])
def test_hizli_referansla_ayni(model, ayar):
    yil = (2016, 2017, 2019, 2020, 2021, 2022, 2023, 2024, 2025)
    d, _ = benzetim_paneli(n_il=40, n_tedavi=4, etki=0.1, egilim=0.03, tohum=11, yillar=yil)
    rng = np.random.default_rng(5)
    P = H.Panel(d, **ayar)
    for n in (3, 4, 10):
        for _ in range(4):
            grup = rng.choice(sorted(d.plaka.unique()), n, replace=False)
            ref = T.imputasyon(d, grup, model=model, **ayar).theta
            assert H.imputasyon_hizli(P, grup, model) == pytest.approx(ref, abs=1e-9)


def test_hizli_2018_korumasi():
    d, _ = benzetim_paneli(yillar=(2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025), tohum=2)
    with pytest.raises(ValueError, match="2018"):
        H.Panel(d, yillar=(2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025))
