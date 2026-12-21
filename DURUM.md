# DURUM — deprem-isg

## ÖZET (2026-12-21 — tur 2 bitti, kararlar alındı; güncel durum aşağıda "KALDIĞIMIZ YER 20:50")
- Faz 1 veri hattı ✅ — panel 810×60; 357/357 ayrıştırma + 18/18 ZORUNLU; 89 test.
- Denetim tur 1 ✅ (reviews/tur1_*.md + hakem). Uygulanan: K01–K19 kod düzeltmeleri; H-01 revize payda (Tablo 1.10),
  H-02 deprem11/ohal10/komsu1, H-03 2018 şiddet kırılımı, H-04 nace_rev_b1, H-08 4 komşu il kura, H-09 bağımsız ulusal toplam.
- **Kullanıcı kararları (2026-12-18):** tedavi = 11 il; birincil sonuç = kaza_g5p (ciddi kaza); başlık/yöntem =
  SDID + Poisson olay çalışması; SGK'dan yayımlanmamış veri kullanıcı tarafından istenecek (liste aşağıda).
- Sırada: ön-analiz planı taslağı `docs/on_analiz_plani.md` → denetim tur 2 → dondurma → Faz 2.

## Denetim tur 2 (2026-12-21)
- `reviews/tur2_veri_hatti.md`: veri hattı Faz 2'ye hazır (P0 yok; 11.340 hücre + 35 rastgele hücre 0 fark; panel SHA d6325c2c…).
  Açık P1: H-06 (θ_W sektör verisi; NACE kaza tabloları 2024'te Rev.2.1'e geçti), H-07 (Tablo 1.7), A-04 nace bayrağı, H-20 lock.
- `reviews/tur2_on_analiz_plani.md`: plan dondurulmaya HAZIR DEĞİL; P2-01…P2-09 P0 (beyan, değiştirilebilirlik,
  yorum kuralı boyutu ≈0, RI tanımı, imputasyon, SDID dejenere λ→2022, Holm, MDE, θ_W verisi). §3'te 4 kullanıcı kararı.
- Kod: `src/deprem_isg/tahmin.py` (PPML+küme SE, A/B havuz, imputasyon, SDID FW, RI, MDE) + `tests/test_tahmin.py` (15 test).
- `scripts/plasebo_guc.py` → `reports/guc_mde.md` (yalnız Donör-60, 10.000 çekiliş; MDE A %9, B %13, C %19).
- Hakem kontrolüm: λ2022 ort. 0,97 ve ω≈eşit DOĞRULANDI; corr(A,C)=0,89 iddiası bende 0,27 (C tanımı farklı: il ort. vs agrega).
- **Kullanıcı kararları (2026-12-21):** birincil kaza_g5p KALIR (§0'da tur 1 tahminleri dürüstçe beyan edilir);
  SDID (C) karar kuralından ÇIKAR, yalnız eşlik eden tahmin (kural A ∧ B); θ_W verisi (H-06) dondurmadan ÖNCE
  çıkarılır; Tablo 1.7 ön dönem tanısı dondurmadan ÖNCE yapılır. Teknik: A/B imputasyon (A ref 2022) birincil.
## KALDIĞIMIZ YER (2026-12-21 20:50)
- Plan **TASLAK v0.2** yazıldı (`docs/on_analiz_plani.md`): imputasyon A (taban 2022) / B, kural A ∧ B (4 durumlu
  tablo), C SDID agrega eşlik eden, RI (asimetrik p, kapalı aralık), MDE, Δ^SD basit sınır b(M)=4,5·M, Holm m=4,
  θ_W beş sektör, tanılar §11. v0.1 git'te (764b52a).
- Kör tanılar bitti: `reports/guc_mde.md` (A 0,092 / B 0,106 / A∧B 0,114, boyut 0,0013; C agrega 0,083, corr(A,C)
  0,89 — denetçi sayıları birebir), `reports/tani_tablo17.md` (g5p eğilimi 0,057→0,042 geniş paydayla; ölümde
  eğilim yok), `reports/zamanda_plasebo.md` (sahte 2021: A +0,052 p 0,37; B −0,022; C +0,105 p 0,17).
- θ_W verisi + Tablo 1.7 ayrıştırıcı + `requirements.lock` (H-20) hazır. pytest 115/115.
- **Şu an:** tur 2b kısa hakem kontrolü çalışıyor → `reviews/tur2b_plan_v02_hakem.md`.
- **Sonra:** hakem bulguları → kullanıcı onayı → dondurma (`docs/on_analiz_plani_v1.md` + SHA + etiket `plan-v1`)
  → commit/push (makale/ hariç; Claude co-author YOK) → `scripts/tahmin.py` (dondurma korumalı) → Faz 2 tahmin.
- Hiçbir şey commit edilmedi (son commit 80f10e1).
- Sırada: kullanıcı kararları → plan v0.2 → kısa hakem turu → dondurma (v1 + SHA + etiket) → Faz 2 tahmin.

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
