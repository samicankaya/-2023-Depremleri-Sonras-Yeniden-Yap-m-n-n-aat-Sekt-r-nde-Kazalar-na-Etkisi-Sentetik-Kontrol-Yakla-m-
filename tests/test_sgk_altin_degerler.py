"""Altın değer testleri: beklenen sayılar ham Excel hücrelerinden elle okunmuştur (2026-12-18).

Her satır: (plaka, yıl, sütun, değer, kaynak hücre açıklaması). Ayrıştırıcıdan bağımsız doğrulama
sağlar; tablo düzeni değişip ayrıştırıcı yanlış sütunu okursa bu testler kırılır.
"""

import pytest

from conftest import cell

ALTIN = [
    # iş kazası (il×cinsiyet tablosu, iş kazası Toplam sütunu)
    (1, 2016, "kaza", 4205, "2016 Tablo 3.2 Adana: E 3806 + K 399"),
    (6, 2016, "mh", 30, "2016 Tablo 3.2 Ankara MH Toplam"),
    (1, 2017, "kaza", 5421, "2017 Tablo 3.1.5 Adana"),
    (1, 2018, "kaza", 6365, "2018 Tablo 3.1.4 Adana"),
    (1, 2023, "kaza", 11931, "2023 Tablo 3.1.4 Adana"),
    (31, 2023, "kaza", 4284, "2023 Tablo 3.1.4 Hatay"),
    (1, 2025, "kaza", 13717, "2025 Tablo 3.1.4 Adana"),
    (6, 2025, "kaza", 57456, "2025 Tablo 3.1.4 Ankara"),
    (6, 2025, "kaza_calisir", 24932 + 11082, "2025 Ankara kaza günü çalışır E+K"),
    # ölüm
    (1, 2016, "olum", 46, "2016 Tablo 3.19 Adana"),
    (1, 2017, "olum", 55, "2017 Tablo 3.1.6 Adana"),
    (31, 2023, "olum", 57, "2023 Tablo 3.1.5 Hatay"),
    (46, 2023, "olum", 61, "2023 Tablo 3.1.5 Kahramanmaraş"),
    (6, 2025, "olum", 161, "2025 Tablo 3.1.5 Ankara"),
    # geçici iş göremezlik (toplam E + K)
    (1, 2016, "gig_gun", 55824 + 2272, "2016 Tablo 3.6 Adana"),
    (1, 2018, "gig_gun", 43253 + 2425, "2018 Tablo 3.1.6 Adana"),
    (1, 2025, "gig_gun", 85165 + 11179, "2025 Tablo 3.1.6 Adana"),
    # sürekli iş göremezlik (Toplam blok, iş kazası Toplam)
    (1, 2016, "sig_ik", 90, "2016 Tablo 3.11 Adana"),
    (1, 2018, "sig_ik", 105, "2018 Tablo 3.1.32 Adana"),
    (6, 2025, "sig_ik", 247, "2025 Tablo 3.1.32 Ankara"),
    # sigortalı / işyeri (Tablo 1.11)
    (1, 2016, "sigortali_t111", 296955, "2016 Tablo 1.11 Adana Toplam (stajyer dahil)"),
    (1, 2016, "sigortali", 291988, "2025 yıllığı Tablo 1.10 Adana 2016 (revize)"),
    (1, 2016, "isyeri", 39616, "2016 Tablo 1.11 Adana Toplam"),
    (1, 2016, "insaat_sigortali", 33272 + 6597 + 6818, "2016 Tablo 1.11 Adana NACE 41+42+43"),
    (1, 2020, "sigortali", 320564, "2020 Tablo 1.11 Adana Toplam"),
    (1, 2025, "sigortali", 349510, "2025 Tablo 1.11 Adana Toplam (NACE 38 'Atık toplama' tuzağı)"),
    (1, 2025, "insaat_sigortali", 27396 + 5437 + 6926, "2025 Tablo 1.11 Adana NACE 41+42+43"),
    # Tur 1 kod denetçisinin ayrıştırıcıdan bağımsız okuduğu hücreler (reviews/tur1_kod.md §3)
    (34, 2021, "kaza_g5p", 28385, "2021 Tablo 3.1.4 İstanbul H+N (5+ gün E+K)"),
    (41, 2022, "kaza_k", 7828, "2022 Tablo 3.1.4 Kocaeli P"),
    (41, 2019, "olum", 41, "2019 Tablo 3.1.5 Kocaeli E"),
    (67, 2024, "olum_mh", 0, "2024 Tablo 3.1.5 Zonguldak H"),
    (31, 2024, "gig_gun_yatarak", 2167, "2024 Tablo 3.1.6 Hatay Σ M…V"),
    (67, 2022, "sig_mh", 26, "2022 Tablo 3.1.32 Zonguldak T"),
    (35, 2020, "sig_ik_ayniyil", 1, "2020 Tablo 3.1.32 İzmir E"),
    (34, 2024, "insaat_isyeri", 41901, "2024 Tablo 1.11 İstanbul NACE 41–43 işyeri"),
    (34, 2024, "sigortali", 4512556, "2024 Tablo 1.11 İstanbul"),
    (31, 2019, "sigortali", 168446, "2019 Tablo 1.11 Hatay"),
    (81, 2017, "isyeri", 8274, "2017 Tablo 1.11 Düzce"),
    # dış veriler
    (34, 2016, "nufus", 14804116, "Eurostat demo_r_pjanaggr3 TR100 2017-01-01"),
    (31, 2024, "nufus", 1562185, "TÜİK iç göç 2024 Hatay nüfus = Eurostat 2025-01-01"),
    (31, 2021, "gsyh_kisi_pps", 11300, "Eurostat nama_10r_3gdp PPS_HAB TR631 2021"),
    (31, 2023, "ruhsat_daire", 3970, "TÜİK yapı izni ruhsat 2023 Hatay"),
    (31, 2024, "aldigi_goc", 52193, "TÜİK iç göç 2024 Hatay"),
    (31, 2023, "hasar_konut_agir", 215255, "SBB 2023 raporu Hatay acil+ağır+yıkık konut"),
]


@pytest.mark.parametrize("plaka,yil,col,beklenen,kaynak", ALTIN, ids=[f"{a[2]}-{a[0]}-{a[1]}" for a in ALTIN])
def test_altin_deger(panel, plaka, yil, col, beklenen, kaynak):
    df, _ = panel
    assert cell(df, plaka, yil, col) == beklenen, kaynak


@pytest.mark.parametrize("yil,col,beklenen", [
    (2023, "kaza", 681401), (2023, "olum", 1966),        # 2023 Toplam satırı (ile atanmamış = 0)
    (2025, "sigortali", 16943851),                        # 2025 Tablo 1.11 Genel toplam
])
def test_ulusal_toplam(panel, yil, col, beklenen):
    df, _ = panel
    assert int(df.loc[df.yil == yil, col].sum()) == beklenen


def test_ayristirma_kontrolleri_tamami_gecti(panel):
    _, log = panel
    f = log.frame()
    k = f[f.sinif == "KONTROL"]
    assert len(k) > 250 and (k.sonuc == "GEÇTİ").all(), k[k.sonuc != "GEÇTİ"].to_string()
    assert (f.loc[f.sinif == "BİLGİ", "sonuc"] == "BİLGİ").all()
