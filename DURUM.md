# DURUM — deprem-isg

## KALDIĞIMIZ YER (2026-12-18 16:00)
- Faz 1 veri hattı ✅ — panel 810×60; 357/357 ayrıştırma + 18/18 ZORUNLU; 89 test.
- Denetim tur 1 ✅ (reviews/tur1_*.md + hakem). Uygulanan: K01–K19 kod düzeltmeleri; H-01 revize payda (Tablo 1.10),
  H-02 deprem11/ohal10/komsu1, H-03 2018 şiddet kırılımı, H-04 nace_rev_b1, H-08 4 komşu il kura, H-09 bağımsız ulusal toplam.
- **Kullanıcı kararları (2026-12-18):** tedavi = 11 il; birincil sonuç = kaza_g5p (ciddi kaza); başlık/yöntem =
  SDID + Poisson olay çalışması; SGK'dan yayımlanmamış veri kullanıcı tarafından istenecek (liste aşağıda).
- Sırada: ön-analiz planı taslağı `docs/on_analiz_plani.md` → denetim tur 2 → dondurma → Faz 2.

## Kullanıcının edinmeye çalıştığı veriler
1. SGK: il × NACE × yıl (2017–2025) kaza (5+ gün) ve ölüm. 2. SGK: il × ay (2022–2024) kaza ve ölüm.
3. SGK: deprem anında iş kazası olarak tescil edilen ölümler, il bazında. 4. SGK tanım soruları (il atama kuralı,
stajyer dahil mi, 2018 kırılımı, Tablo 1.10 referans ayı). 5. SGK aylık bülten il × ay sigortalı 2022–2025.
6. (isteğe bağlı) TÜİK iç göç 2016–2021.

## Komutlar
- Panel: `.venv/Scripts/python scripts/build_panel.py`
- Test: `.venv/Scripts/python -m pytest`
- Ham veri bütünlüğü: `.venv/Scripts/python scripts/make_manifest.py --check`

## Açık sorular / riskler
- 2023 OHAL ölüm sıçraması: deprem anında ölen çalışanlar iş kazası mı sayıldı? (SGK açıklaması aranmalı)
- Tablo 1.11 sigortalı sayısının referans ayı (Aralık mı, yıllık ortalama mı) metaveride yazmıyor.
- Ulusal 2022→2023 sigortalı düşüşü (17,33 → 16,41 milyon) — tanım değişikliği mi?
- Kullanıcıya: amaç (ders/yarışma/makale), teslim tarihi, ekip, R kullanımı.

## GitHub
- Uzak depo: https://github.com/samicankaya/-2023-Depremleri-Sonras-Yeniden-Yap-m-n-n-aat-Sekt-r-nde-Kazalar-na-Etkisi-Sentetik-Kontrol-Yakla-m- (`main`, ilk push 2026-12-18, 301883b).
- Ham veri depoya girmez (.gitignore); bütünlük `data/raw/MANIFEST.sha256`.
- Commit'lere Claude Co-Authored-By satırı EKLENMEZ (kullanıcı tercihi).
