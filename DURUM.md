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
## KALDIĞIMIZ YER (2026-12-22 08:15) — ANALİZ BİTTİ, SIRADA MAKALE
**Devam etmek için:** bu bölümü ve `reports/bulgular_ozeti.md`'yi oku; sonra aşağıdaki "Sıradaki iş"ten başla.

**Bitenler (hepsi GitHub'da, son commit 03ca27c; yerel = origin):**
- Plan v1 (`plan-v1`) ve ML eki (`plan-v1-ek-ml`) donduruldu ve koşuldu. Kullanıcı kararı: "proje ML'in dışına
  çıkmamalı" → ML karşı-olgusalı projenin parçası; birincil karar kuralı (A ∧ B) değişmedi.
- Birincil: **durum 4 "ön dönem eğilim varsayımına bağlı, belirsiz"** (A +0,068 [+0,003; +0,124] p 0,040;
  B −0,055 p 0,28; SDID +0,045). İkincillerde Holm sonrası anlamlı yok. 30+ sağlamlık sürümü durum 4.
  Ağır-4 A ≈ 0; Orta-4 A'yı Gaziantep sürüklüyor.
- ML: orman +0,042 p 0,21 ("etki saptanamadı"), ama eşdeğer CV başarısındaki ortalama/lasso +0,064/+0,065 p 0,03
  → sonuç öğreniciye duyarlı; ML A'dan bağımsız kanıt değil (corr 0,97; zamanda plasebo +0,068).
- Üç bağımsız opus denetimi DOĞRULANDI: `reviews/tur3a_*`, `tur3b_*`, `tur3c_*`. Bulguları işlendi; sapmalar #1–#9.
- Sağlamlık dağılımları temiz önbellekten yeniden üretildi (1.654 sayı birebir aynı). 130 test geçiyor.
- Çıktılar: `reports/bulgular_ozeti.md` (önerilen makale özeti §6), `sonuc_birincil.md`, `sonuc_saglamlik.md`,
  `sonuc_ml.md`, şekiller `reports/sekil1_olay_calismasi.png`, `reports/sekil2_karsi_olgusal.png`.
- SGK veri talep mektubu kullanıcıya verildi (2026-12-22); veri gelirse plan §12'ye göre ek analiz.

**Sıradaki iş — makale (KSU-JES), `makale/build.py` (git DIŞI, commit etme):**
- Kullanıcı "şimdilik bırak" demişti; kullanıcı açıkça "makaleye devam" demeden başlama.
- Doldurulacak yer tutucular: Öz/Abstract'taki [[birincil sonuç]] cümlesi; "Nedensel Etki Tahminleri" alt bölümü
  ve Tablo 5 (A/B/C + ML satırı); Tartışma 1. paragraf; Sonuç paragrafı; yöntem kısmındaki "yapılacaktır /
  dondurulacak" gelecek zaman ifadeleri geçmiş zamana; ML yöntemi alt bölümü eklenecek; sağlamlık/heterojenlik
  paragrafı (`reviews/tur3b_*` §4), ML paragrafı (`reviews/tur3c_*` §5), özet (`bulgular_ozeti.md` §6);
  Şekil 2 (olay çalışması) eklenebilir. Panel kontrol/test sayıları (357/89) güncellenmeli (şimdi 130 test).
- Kullanıcıdan gerekenler: e-posta (gizli; yer tutucu [e-posta] kalsın), bölüm adları (Sami ve Berkay), lisans.
- Yorum yasakları: A'nın p 0,04'ü "etki var" diye, B'nin negatif işareti "azalma" diye, ML orman sonucu
  "ML etkiyi dışladı" diye sunulamaz. Yapay zeka katkı beyanı korunur.

**Küçük teknik borç:** A-04 nace_rev_b1 sabit kodlu; H-19 sözlük notu (ESAW g4+g5p); depo lisansı kararı.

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
