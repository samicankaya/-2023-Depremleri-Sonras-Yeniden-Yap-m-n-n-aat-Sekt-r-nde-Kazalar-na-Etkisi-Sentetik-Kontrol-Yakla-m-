"""Ayrıştırıcının ve hattın kırılganlığa karşı testleri (tur 1 kod denetimi K01–K16 sonrası).

Mutasyon testleri: gerçek SGK sayfası bellekte bozulur (sütunlar başlıklarıyla birlikte yer
değiştirir) ve ayrıştırıcının sessizce yanlış veri üretmek yerine HATA vermesi beklenir.
"""
import openpyxl
import pandas as pd
import pytest

from deprem_isg import sgk
from deprem_isg.checks import run_checks
from deprem_isg.paths import PROCESSED

YIL = 2025


@pytest.fixture(scope="module")
def wb3():
    wb = openpyxl.load_workbook(sgk.yearbook_file(YIL, "3"), read_only=True, data_only=True)
    yield wb
    wb.close()


def _swap(rows, a, b):
    out = []
    for r in rows:
        r = list(r)
        if len(r) > max(a, b):
            r[a], r[b] = r[b], r[a]
        out.append(tuple(r))
    return out


# (ayrıştırıcı, başlık kalıbı, sütun a, sütun b) — tur 1'de SESSİZ YANLIŞ üreten mutasyonlar
MUTASYONLAR = [
    ("parse_kaza", sgk.PAT_KAZA, 4, 5),      # E: 2 gün ↔ 3 gün
    ("parse_kaza", sgk.PAT_KAZA, 5, 6),      # E: 3 gün ↔ 4 gün
    ("parse_kaza", sgk.PAT_KAZA, 12, 13),    # K: 4 gün ↔ 5+ gün
    ("parse_sig", sgk.PAT_SIG, 18, 19),      # MH Kadın ↔ MH Toplam
    ("parse_kaza", sgk.PAT_KAZA, 14, 15),    # iş kazası E ↔ K (zaten yakalanıyordu)
]


@pytest.mark.parametrize("fn,pat,a,b", MUTASYONLAR, ids=[f"{m[0]}-{m[2]}<->{m[3]}" for m in MUTASYONLAR])
def test_sutun_mutasyonu_yakalanir(wb3, monkeypatch, fn, pat, a, b):
    real = sgk.find_sheet

    def bozuk(wb, pattern, yil):
        name, rows = real(wb, pattern, yil)
        return (name, _swap(rows, a, b)) if pattern == pat else (name, rows)

    monkeypatch.setattr(sgk, "find_sheet", bozuk)
    with pytest.raises(AssertionError):
        getattr(sgk, fn)(wb3, YIL, sgk.ParseLog())


def test_gig_ayakta_yatarak_blok_degisimi_yakalanir(wb3, monkeypatch):
    real = sgk.find_sheet

    def bozuk(wb, pattern, yil):
        name, rows = real(wb, pattern, yil)
        if pattern != sgk.PAT_GIG:
            return name, rows
        out = []
        for r in rows:
            r = list(r)
            if len(r) >= 22:
                r[2:12], r[12:22] = r[12:22], r[2:12]
            out.append(tuple(r))
        return name, out

    monkeypatch.setattr(sgk, "find_sheet", bozuk)
    with pytest.raises(AssertionError):
        sgk.parse_gig(wb3, YIL, sgk.ParseLog())


def test_yanlis_yil_dosyasi_reddedilir(wb3):
    """2025 dosyası 2024 diye okunursa başlıktaki yıl uyuşmazlığı hata vermeli (K05)."""
    with pytest.raises(ValueError, match="yanlış yıl"):
        sgk.parse_kaza(wb3, 2024, sgk.ParseLog())


@pytest.mark.parametrize("bad", ["1,234", "2.5", "12,7", "0,4", True, float("nan"), "=SUM(A1)", "abc"])
def test_num_belirsiz_metni_reddeder(bad):
    with pytest.raises(ValueError):
        sgk._num(bad, "t", [0])


def test_csv_gidis_donus(panel):
    """Yayımlanan CSV, bellekteki panelle tam aynı olmalı (K04: eski %.6g yuvarlaması)."""
    df, _ = panel
    csv = pd.read_csv(PROCESSED / "panel_il_yil.csv", dtype={c: "Int64" for c in df.columns
                                                             if str(df[c].dtype) == "Int64"})
    pd.testing.assert_frame_equal(csv, df, check_dtype=False, check_exact=False, rtol=1e-12)
    assert b"\r\n" not in (PROCESSED / "panel_il_yil.csv").read_bytes()[:10000]


def test_manifesto_uyumlu():
    import sys
    from deprem_isg.paths import ROOT
    sys.path.insert(0, str(ROOT / "scripts"))
    from make_manifest import diff_manifest
    assert diff_manifest() == []


def test_aykiri_kurali_dusuk_tabandan_sicramayi_yakalar(panel):
    """Adıyaman 2023 ölüm 3→11 eski asimetrik kuralda kaçıyordu (K11)."""
    df, log = panel
    a = run_checks(df, log)["aykiri"]
    assert ((a.degisken == "olum") & (a.plaka == 2) & (a.yil == 2023)).any()


def test_ohal_eksik_doz_hata_verir(monkeypatch):
    from deprem_isg import panel as P
    real = P.load_hasar

    def eksik(log):
        h = real(log)
        return h[h.plaka != 31]          # Hatay'ın hasar satırı kayboldu

    monkeypatch.setattr(P, "load_hasar", eksik)
    with pytest.raises(ValueError, match="doz"):
        P.build_panel()
