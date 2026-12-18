# DURUM — deprem-isg

## KALDIĞIMIZ YER (2026-12-18)
- Faz 0 (veri toplama) ✅ · Faz 1 (veri hattı) ✅ ilk sürüm: panel 810×55, 326/326 ayrıştırma + 15/15 panel kontrolü, 49 test geçiyor.
- Bağımsız istatistik uzmanı denetimi başlatıldı → reviews/ (tur 1).
- Sırada: denetim bulgularını işlemek → Faz 2 (keşifsel analiz).

## Komutlar
- Panel: `.venv/Scripts/python scripts/build_panel.py`
- Test: `.venv/Scripts/python -m pytest`
- Ham veri bütünlüğü: `.venv/Scripts/python scripts/make_manifest.py --check`

## Açık sorular / riskler
- 2023 OHAL ölüm sıçraması: deprem anında ölen çalışanlar iş kazası mı sayıldı? (SGK açıklaması aranmalı)
- Tablo 1.11 sigortalı sayısının referans ayı (Aralık mı, yıllık ortalama mı) metaveride yazmıyor.
- Ulusal 2022→2023 sigortalı düşüşü (17,33 → 16,41 milyon) — tanım değişikliği mi?
- Kullanıcıya: amaç (ders/yarışma/makale), teslim tarihi, ekip, R kullanımı.
