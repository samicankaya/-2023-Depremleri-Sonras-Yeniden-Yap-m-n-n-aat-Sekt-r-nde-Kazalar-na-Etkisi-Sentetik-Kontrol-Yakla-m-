"""81 il kanonik listesi ve il adı normalizasyonu.

Kaynaklar farklı yazımlar kullanır ("Kahramanmaraş", "K.Maraş", "İçel"/"Mersin", büyük
harf "İ"/"I" farkları). Bütün birleştirmeler `norm()` ile üretilen ASCII anahtar üzerinden
ve `config/iller.csv` içindeki plaka kodu ile yapılır.
"""

from __future__ import annotations

import re
from functools import lru_cache

import pandas as pd

from .paths import CONFIG

_TR = str.maketrans({"ç": "c", "ğ": "g", "ı": "i", "ö": "o", "ş": "s", "ü": "u",
                     "â": "a", "î": "i", "û": "u"})

# Kaynaklarda görülebilen eski/kısa adlar -> kanonik normalize ad
ALIASES = {
    "icel": "mersin",
    "afyon": "afyonkarahisar",
    "kmaras": "kahramanmaras",
    "maras": "kahramanmaras",
    "antep": "gaziantep",
    "urfa": "sanliurfa",
}

# 6 Şubat 2023 depremleri: Olağanüstü Hal (OHAL) ilan edilen 11 il (plaka kodları)
# Analizin tedavi grubu: 6 Şubat 2023 depremlerinden etkilenen 11 il (kullanıcı kararı, 2026-12-18).
DEPREM11 = (1, 2, 21, 23, 27, 31, 44, 46, 63, 79, 80)
# Resmî OHAL: Cumhurbaşkanı Kararı 6785, Resmî Gazete 08.02.2023 / 32098 — 10 il (Elazığ yok).
OHAL10 = tuple(p for p in DEPREM11 if p != 23)
OHAL_ILLERI = DEPREM11  # geriye uyumluluk


def norm(name: object) -> str:
    """Türkçe il adını karşılaştırılabilir ASCII anahtara çevirir.

    >>> norm("  Kahramanmaraş ")
    'kahramanmaras'
    >>> norm("İSTANBUL") == norm("istanbul")
    True
    >>> norm("Iğdır")
    'igdir'
    """
    s = str(name).strip()
    s = s.replace("İ", "i").replace("I", "ı").lower().translate(_TR)
    s = re.sub(r"[^a-z]", "", s)
    return ALIASES.get(s, s)


@lru_cache(maxsize=1)
def load_iller() -> pd.DataFrame:
    """config/iller.csv: plaka, il, il_norm, nuts3, deprem11, ohal10, komsu1."""
    df = pd.read_csv(CONFIG / "iller.csv", dtype={"plaka": int, "nuts3": str})
    if len(df) != 81 or df["plaka"].nunique() != 81 or df["il_norm"].nunique() != 81:
        raise ValueError("config/iller.csv 81 benzersiz il içermiyor")
    return df


@lru_cache(maxsize=1)
def _norm_to_plaka() -> dict[str, int]:
    return dict(zip(load_iller()["il_norm"], load_iller()["plaka"]))


def plaka_of(name: object) -> int | None:
    """İl adından plaka kodu; tanınmayan ad (ör. 'Toplam') için None."""
    return _norm_to_plaka().get(norm(name))


def require_plaka(name: object) -> int:
    p = plaka_of(name)
    if p is None:
        raise KeyError(f"Tanınmayan il adı: {name!r}")
    return p
