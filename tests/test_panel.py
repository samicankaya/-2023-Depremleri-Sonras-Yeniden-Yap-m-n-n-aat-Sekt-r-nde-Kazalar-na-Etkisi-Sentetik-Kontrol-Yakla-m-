import numpy as np

from conftest import cell
from deprem_isg.checks import run_checks
from deprem_isg.panel import COLUMNS


def test_panel_yapisi(panel):
    df, _ = panel
    assert list(df.columns) == COLUMNS
    assert len(df) == 810 and not df.duplicated(["plaka", "yil"]).any()
    assert sorted(df.yil.unique()) == list(range(2016, 2026))


def test_zorunlu_kontroller(panel):
    df, log = panel
    chk = run_checks(df, log)
    assert chk["failed"].empty, chk["failed"].to_string()


def test_nufus_hizalamasi(panel):
    """Eurostat 1 Ocak 2023 toplamı (85.279.553) = panel 2022 yıl sonu nüfusu = TÜİK ADNKS 2022."""
    df, _ = panel
    assert int(df.loc[df.yil == 2022, "nufus"].sum()) == 85279553
    assert int(df.loc[df.yil == 2025, "nufus"].sum()) == 86092168   # TÜİK 2025 (Eurostat 2026 yok)


def test_tedavi_gostergeleri(panel):
    df, _ = panel
    assert df.loc[df.tedavi == 1, "plaka"].nunique() == 11
    assert set(df.loc[df.tedavi == 1, "yil"]) == {2023, 2024, 2025}
    assert df.kismi_tedavi.sum() == 11
    assert (df.loc[df.deprem11 == 0, "hasar_konut_agir"] == 0).all()
    kura_disi = df.loc[(df.deprem11 == 0) & (df.kura_konut > 0) & (df.yil == 2023)]
    assert dict(zip(kura_disi.plaka, kura_disi.kura_konut)) == {12: 89, 38: 288, 58: 164, 62: 298}
    assert (kura_disi.komsu1 == 1).all()


def test_oranlar(panel):
    df, _ = panel
    r = df.iloc[0]
    assert np.isclose(r.kaza_100k, r.kaza / r.sigortali * 1e5)
    assert np.isclose(cell(df, 31, 2023, "olum_100k"), 57 / cell(df, 31, 2023, "sigortali") * 1e5)


def test_hasar_toplamlari(panel):
    df, _ = panel
    h = df[df.yil == 2023]
    assert int(h.hasar_konut_agir.sum()) == 518009
    assert int(h.kura_konut.sum()) == 433667          # SBB 2026 Tablo 10 toplamı (4 komşu il dahil)


def test_sigortali_revize_seri(panel):
    """2016 payda: güncel yıllığın Tablo 1.10'u (stajyer/kursiyer hariç). Denetim tur 1 R-01/H-01."""
    df, _ = panel
    assert int(df.loc[df.yil == 2016, "sigortali"].sum()) == 13415843
    assert int(df.loc[df.yil == 2016, "sigortali_t111"].sum()) == 13775188
    assert int(df.loc[df.yil == 2017, "sigortali"].sum()) == 14477817
    assert cell(df, 1, 2016, "sigortali") == 291988
    later = df[df.yil >= 2019]
    assert (later.sigortali == later.sigortali_t111).all()


def test_kirilma_isaretleri(panel):
    df, _ = panel
    assert set(df.loc[df.siddet_kirilim == 1, "yil"]) == {2018}
    assert df.loc[df.yil == 2018, ["kaza_g5p_100k", "gig_gun_kaza"]].isna().all().all()
    assert set(df.loc[df.nace_rev_b1 == 2.1, "yil"]) == {2025}
