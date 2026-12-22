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
## KALDIĞIMIZ YER (2026-12-22 12:45) — MAKALE TASLAĞI DOLDURULDU
**Devam etmek için:** bu bölümü oku. Analiz sonuçları `reports/bulgular_ozeti.md`'de (değişmedi; son analiz commit'i 03ca27c).

**Makale (KSU-JES), kullanıcı 2026-12-22'de "makaleye devam" dedi; yapıldı:**
- `makale/build.py` (git DIŞI; `makale/` .gitignore'da) yeniden yazıldı: Öz/Abstract sonuçla (171 / 197 sözcük, sınır 200),
  anahtar kelimeler (5), yöntem dondurulmuş plana uyduruldu (Poisson imputasyon A/B Eşitlik 1–2, θ Eşitlik 3, E_std 4,
  ML Eşitlik 5; A ∧ B karar kuralı; C eşlik eden; "Analiz Planı ve Beyan" alt bölümü §0 beyanıyla), gelecek zamanlar
  geçmişe çevrildi, Tablo 5 (A/B/C + 3 ML), Şekil 2 (gözlenen + A/B/ML karşı-olgusal, `makale/sekil_makale.py`, 300 dpi),
  Tablo 6 (ikinciller), heterojenlik/sağlamlık, Tartışma, Sonuç, YZ beyanı (analiz + denetimler eklendi).
  Tablo 2: 130 test, tur 2 11.375 hücre 0 fark.
- İl sınırları atfı düzeltildi: Turhan (2022), tr-geojson, OSM/ODbL (`data/raw/external/geo/KAYNAK.md`).
- Yeni kaynaklar (künyeler Crossref/JMLR'den doğrulandı): Borusyak vd. 2024, Breiman 2001, Holm 1979, Pedregosa vd. 2011.
- Yazar bilgisi `makale/yazar.json`'da (kullanıcının .docx'e elle girdiği bölüm + e-posta; build.py okuyor).
- Çıktı: `Downloads/KSU-JES-deprem-isg-makale.docx` ve `.pdf` (12 sayfa; her sayfa render edilip kontrol edildi:
  tablo notları tabloyla, Şekil 1/Tablo 5 boşlukları metinle dolduruldu). Eski sürüm `makale/eski/`.
- Yeniden üretim: `cd makale && ../.venv/Scripts/python sekil_makale.py` (şekil), sonra SİSTEM python'u ile
  `python build.py ~/Downloads/KSU-JES-Sablon.docx <çıktı.docx> sekil1.png` ve `python render.py <çıktı.docx>`
  (.venv'de python-docx yok).

- Alan yazını paragrafı yazıldı (Giriş 3. paragraf): Toyosawa vd. 2011, Hino 2010, Itoh vd. 2013, Delp vd. 2009,
  Kalkan ve Gerdan 2025 — hepsinin özeti/ilk sayfası okundu; İSİG raporlarına erişilemedi, atıf yok.

- Makaleye Tablo 6 eklendi (ML öğrenicilerinin LOO-CV RMSE, göreli RMSE, MDE, zamanda plasebo, θ_T); ikincil
  sonuçlar Tablo 7 oldu; "%3 düşük" (MSE) → RMSE'de %1,5 düzeltildi. Makale 12 sayfa.
- Baştan sona kontrol (2026-12-22 15:50): GİRİŞ başlığı (Python upper → GIRIŞ) düzeltildi; Eurostat/TÜİK 2026
  atıfı eklendi; zamanda plasebo cümlesi (+0,030…+0,069), Spearman ifadesi, 17 özellik listesi, EN özet "their"
  düzeltildi. EN özet tam 200 kelime — bir kelime daha eklenmez.
- SGK bilgi edinme başvurusu hazır (Downloads: SGK-bilgi-edinme-basvurusu.pdf + Ek-2_SGK_talep_tablolari.xlsx).
**Lisans (2026-12-22):** kod MIT (`LICENSE`), kod dışı içerik CC BY 4.0 (`LICENSE-data`), OSM/ODbL notu README'de.
**Kalan:** Geliş/Kabul tarihleri dergide.
Yorum yasakları (metin bunlara uyuyor): A'nın p 0,04'ü "etki var" değil; B'nin işareti "azalma" değil; ML orman
"etkiyi dışladı" değil.

**Küçük teknik borç:** A-04 nace_rev_b1 sabit kodlu; H-19 sözlük notu (ESAW g4+g5p).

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
