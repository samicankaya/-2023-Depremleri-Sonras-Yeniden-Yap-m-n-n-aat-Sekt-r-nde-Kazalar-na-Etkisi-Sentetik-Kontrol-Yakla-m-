"""θ_W sektör verisi: altın değerler (tur 1 hakem ve tur 2 bağımsız okuma) ve özdeşlikler."""

import pandas as pd
import pytest

from deprem_isg import sektor as S


@pytest.fixture(scope="module")
def sektor():
    ulg, ilg, log = S.build_sektor()
    return ulg, ilg, log


def test_kontroller_gecti(sektor):
    f = sektor[2].frame()
    assert (f[f.sinif == "KONTROL"].sonuc == "GEÇTİ").all()
    assert (f.sinif == "KONTROL").sum() == 4 * len(S.YILLAR)


@pytest.mark.parametrize("yil,grup,kol,beklenen", [
    (2022, "insaat", "olum", 422),       # tur 1 hakem
    (2024, "insaat", "olum", 552),       # tur 1 hakem
    (2023, "insaat", "kaza_g5p", 19210),  # tur 2 bağımsız okuma
])
def test_altin_degerler(sektor, yil, grup, kol, beklenen):
    ulg = sektor[0]
    assert ulg.loc[(ulg.yil == yil) & (ulg.grup == grup), kol].item() == beklenen


def test_ulusal_olum_2023(sektor):
    assert sektor[0].query("yil == 2023").olum.sum() == 1966


def test_insaat_sigortali_panel_ile_ayni(sektor, panel):
    ilg = sektor[1]
    df = panel[0]
    a = ilg[ilg.grup == "insaat"].set_index(["plaka", "yil"]).sigortali
    b = df[df.yil >= 2017].set_index(["plaka", "yil"]).insaat_sigortali
    pd.testing.assert_series_equal(a.sort_index(), b.sort_index().astype(a.dtype), check_names=False)


def test_beklenen_toplami_ulusal_sayiya_esit(sektor):
    """Σ_i E_std_it = Σ_s λ_st · Σ_i S_its = Σ_s sonuç_st (bölüme atanmış sayımlar)."""
    ulg, ilg, _ = sektor
    E = S.beklenen_std(ulg, ilg)
    for c in ("kaza", "kaza_g5p", "olum"):
        a = E.groupby("yil")[f"E_{c}_std"].sum()
        b = ulg.groupby("yil")[c].sum()
        pd.testing.assert_series_equal(a, b.astype(float), check_names=False, rtol=1e-12)


def test_grup_esleme():
    assert S.grup_of(41) == S.grup_of(43) == "insaat"
    assert S.grup_of(45) == "diger" and S.grup_of(68) == "diger"
    assert S.grup_of(5) == "madencilik" and S.grup_of(33) == "imalat" and S.grup_of(53) == "ulastirma"
