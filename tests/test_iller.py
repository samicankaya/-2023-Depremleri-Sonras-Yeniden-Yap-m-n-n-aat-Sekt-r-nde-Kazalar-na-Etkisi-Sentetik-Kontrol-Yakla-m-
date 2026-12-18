import pytest

from deprem_isg.iller import load_iller, norm, plaka_of


@pytest.mark.parametrize("raw,expected", [
    ("Kahramanmaraş", "kahramanmaras"), ("  KAHRAMANMARAŞ ", "kahramanmaras"), ("K.Maraş", "kahramanmaras"),
    ("İstanbul", "istanbul"), ("ISPARTA", "isparta"), ("Iğdır", "igdir"), ("İçel", "mersin"),
    ("Afyon", "afyonkarahisar"), ("Şanlıurfa", "sanliurfa"), ("Elazığ", "elazig"),
])
def test_norm(raw, expected):
    assert norm(raw) == expected


def test_iller_listesi_tam():
    il = load_iller()
    assert len(il) == 81 and il.plaka.tolist() == list(range(1, 82))
    assert il.nuts3.nunique() == 81 and il.nuts3.str.match(r"^TR[0-9A-C]\d{2}$").all()
    assert sorted(il.loc[il.ohal == 1, "plaka"]) == [1, 2, 21, 23, 27, 31, 44, 46, 63, 79, 80]


def test_plaka_of():
    assert plaka_of("Hatay") == 31 and plaka_of("Düzce") == 81 and plaka_of("Toplam Total") is None
