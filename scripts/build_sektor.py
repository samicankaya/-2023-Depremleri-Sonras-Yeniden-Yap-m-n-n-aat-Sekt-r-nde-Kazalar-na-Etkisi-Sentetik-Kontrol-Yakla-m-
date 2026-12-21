"""θ_W sektör verisini üretir (H-06 / A-01): ulusal sektör grubu hızları, il × grup sigortalı, standardize beklenen.

Kullanım: python scripts/build_sektor.py
Çıktı: data/processed/sektor_ulusal_grup.csv, il_sektor_sigortali.csv, beklenen_std.csv; reports/sektor_kalite.md
"""

import hashlib
import sys
import warnings
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

from deprem_isg import sektor as S  # noqa: E402
from deprem_isg.paths import PROCESSED, REPORTS  # noqa: E402


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def main():
    ulg, ilg, log = S.build_sektor()
    E = S.beklenen_std(ulg, ilg)
    yollar = {"sektor_ulusal_grup.csv": ulg, "il_sektor_sigortali.csv": ilg, "beklenen_std.csv": E}
    for ad, df in yollar.items():
        df.to_csv(PROCESSED / ad, index=False, lineterminator="\n")
    f = log.frame()
    n_k = (f.sinif == "KONTROL").sum()
    n_g = (f.sonuc == "GEÇTİ").sum()
    tablo = ulg.assign(**{f"hiz_{c}_100k": ulg[c] / ulg.sigortali * 1e5 for c in ("kaza_g5p", "olum")})
    satir = "\n".join(
        f"| {r.yil} | {r.grup} | {r.sigortali:,} | {r.kaza_g5p:,} | {r.olum:,} | {r.hiz_kaza_g5p_100k:.1f} | {r.hiz_olum_100k:.1f} |"
        .replace(",", ".") for r in tablo.itertuples())
    rapor = f"""# Sektör verisi (θ_W) — üretim ve kalite raporu

Betik: `scripts/build_sektor.py` (modül `src/deprem_isg/sektor.py`). Kontroller: **{n_g}/{n_k} geçti**.

## Tanımlar
- Sektör grupları (NACE bölüm kodu): madencilik 05–09, imalat 10–33, inşaat 41–43, ulaştırma 49–53, diğer (kalan).
- Pay: SGK Bölüm 3, Tablo 3.1.1 (4a) bölüm alt toplamları (kaza, 5+ = Erkek 5+ + Kadın 5+) ve Tablo 3.1.2 (4a)
  (iş kazası sonucu ölüm, Toplam). Payda: Bölüm 1, Tablo 1.11 il × bölüm zorunlu sigortalı (ulusal = Σ il).
- λ_st = ulusal sonuç_st / ulusal sigortalı_st; E_std_it = Σ_s S_its · λ_st (`beklenen_std.csv`).
- Sınıflama: kaza tabloları 2024'ten, Tablo 1.11 2025'ten NACE Rev.2.1 (bölüm sayısı 88 → 87). 2024'te pay
  Rev.2.1, payda Rev.2: 41.10'un 68.12'ye geçişi nedeniyle inşaat λ'sı 2024'te ≈ %1 aşağı yanlı olabilir.
- 2016 üretilmez (Tablo 1.11 stajyer/kursiyer içerir, H-01). 2018 5+ kırılımı bozuktur; `kaza_g5p` için kullanılmaz.

## Ulusal sektör grubu × yıl

| Yıl | Grup | Sigortalı | Ciddi kaza (5+) | Ölüm | 5+ / 100 bin | Ölüm / 100 bin |
|---|---|---|---|---|---|---|
{satir}

## Çıktı SHA-256 (LF)
""" + "\n".join(f"- `data/processed/{ad}`: `{sha(PROCESSED / ad)}`" for ad in yollar) + "\n"
    (REPORTS / "sektor_kalite.md").write_text(rapor, encoding="utf-8")
    print(f"kontroller {n_g}/{n_k} geçti; rapor reports/sektor_kalite.md")
    if n_g != n_k:
        sys.exit(1)


if __name__ == "__main__":
    main()
