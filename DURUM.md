# DURUM — deprem-isg

## KALDIĞIMIZ YER (2026-12-18 15:30)
- Faz 0 ✅ · Faz 1 veri hattı ✅ (panel 810×55).
- Denetim tur 1 tamam: `reviews/tur1_resmi_istatistik.md`, `tur1_nedensel.md`, `tur1_kod.md`; hakem raporu `tur1_hakem.md` bekleniyor.
- Kod denetimi düzeltmeleri uygulandı (K01–K06, K09, K11–K19, K23): tüm sütun başlıkları doğrulanıyor, yıl kontrolü, katı sayı okuma, CSV tam hassasiyet + LF, manifesto ön kontrolü. 307/307 kontrol + 16/16 ZORUNLU, 86 test.
- Açık (hakem kararı + kullanıcı kararı bekliyor): 2016 payda (stajyer dahil, R-01), 2023 EYT kırılması (R-02), 2018 şiddet kırılımı (R-03), deprem anı ölümleri (R-04), Elazığ/OHAL tanımı (R-07), SCM yerine Poisson olay çalışması önerisi (N), OHAL dışı 4 ilin kura konutu (K10).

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
