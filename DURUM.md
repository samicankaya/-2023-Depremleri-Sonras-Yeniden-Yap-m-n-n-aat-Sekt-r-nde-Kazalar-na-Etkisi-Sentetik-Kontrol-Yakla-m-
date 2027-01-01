# DURUM — deprem-isg (son güncelleme 2027-01-01, 17:35)

> **Yeni sohbette:** "deprem-isg DURUM.md oku, devam et" yeterli. Önce §1 (kısa özet) ve §6 (sıradaki adımlar).
> Proje bir **makine öğrenmesi projesidir**; anlatı ML merkezlidir, A/B kestiricileri karşılaştırma olarak sunulur
> (kullanıcı bunu defalarca vurguladı).

---

## 1. Kısa özet

- **Soru:** 6 Şubat 2023 depremleri sonrası yeniden yapım, deprem bölgesindeki 11 ilde sigortalı başına ciddi iş
  kazası (5+ gün iş göremezlik) hızını artırdı mı?
- **Veri:** SGK yıllıkları 2016–2025, 81 il × 10 yıl = 810 gözlem; Eurostat, TÜİK, SBB, OSM ile birleştirildi.
- **Ana sonuç (dondurulmuş plan):** durum 4, **belirsiz**.
  - A (paralel eğilim): +0,068 (p 0,040).
  - B (ön dönem eğilimi sürer): −0,055 (p 0,28).
  - Bölge depremden önce de donörlerden hızlı artıyordu; bu ön dönem eğilimi donör dağılımının 99,94. yüzdeliğinde.
- **ML karşı-olgusal (hız):** rastgele orman +0,042 (p 0,21). Ortalama ve lasso p ≈ 0,03, yani sonuç öğreniciye
  duyarlı. LOO-CV RMSE'de orman 0,0789, ortalama 0,0800.
- **ML tahmin modülü (sayı, 2026-12-30):**
  - 2027 tahmini: Türkiye 169.412, deprem bölgesi 16.622 ciddi kaza.
  - "Deprem olmasaydı": 2025'te +%11,7 fazla kaza var, ama sigortalı artışı hesaba katılınca fark ≈ 0.
- **Teslim edilenler:** 16 slaytlık sunum, konuşma metni, makale taslağı (KSÜ JES), SGK bilgi edinme başvurusu,
  masaüstü klasörü.
- **Makale (2027-01-01):** tur 4 hakeminin 14 zorunlu düzeltmesi uygulandı, "Deprem-11" → "deprem bölgesi",
  keşifsel ML tahmin bölümü eklendi (Tablo 8–9, Şekil 3). 15 sayfa, her sayfa render edilip kontrol edildi;
  Abstract 199 sözcük. Downloads ve masaüstü 03_Makale güncellendi; eski nüsha `eski/…_2026-12-22`.
- **Git:** 2027-01-01 commit + push (§5).

---

## 2. Kronoloji: en baştan bugüne

### 2026-12-09 — Proje seçimi
- SGK verisiyle yapılacak proje olarak "yeniden yapımın inşaat kazalarına etkisi" seçildi.
- İlk plan: `C:\Users\samic\Desktop\Deprem-ISG Projesi\deprem-isg-proje-plani.md` (depoda `docs/proje_plani.md`).

### 2026-12-18 — Faz 0–1: veri ve panel
- **Faz 0 bulgusu:** SGK il tablolarında il × sektör kaza tablosu yok. Bu yüzden soru il toplam ciddi kaza hızına
  kaydırıldı; inşaat payı (Tablo 1.11) açıklayıcı olarak kullanıldı.
- **Veri:** SGK 2016–2025 yıllıkları indirildi. TÜİK yapı izni ve iç göçü kullanıcı elle verdi (TÜİK otomatik
  erişime kapalı).
- **Panel:** `scripts/build_panel.py`, 810 satır × 60 sütun. Kontroller: 357/357 ayrıştırma, 18/18 zorunlu.
- **Denetim:** kullanıcı her aşamada profesyonel denetim istedi. Her tur 3 bağımsız opus denetçi + hakem ile
  yapıldı; raporlar `reviews/turN_*.md`.
- **Tur 1 ve kullanıcı kararları (yeniden tartışma):**
  - tedavi grubu = 11 il, Elazığ dahil (`deprem11`; OHAL-10 yalnız sağlamlık);
  - birincil sonuç = `kaza_g5p`;
  - Komşu-10 analiz dışı, karşılaştırma havuzu Donör-60.
- **GitHub:** https://github.com/samicankaya/-2023-Depremleri-Sonras-Yeniden-Yap-m-n-n-aat-Sekt-r-nde-Kazalar-na-Etkisi-Sentetik-Kontrol-Yakla-m- (`main`).

### 2026-12-21 — Tur 2 ve ön-analiz planı
- Veri hattı hazır bulundu: 11.375 hücre ham kaynaktan yeniden okundu, 0 fark.
- **Kullanıcı kararları:** SDID (C) karar kuralından çıktı, yalnız eşlik eden tahmin. Karar kuralı A ∧ B.
  θ_W sektör verisi ve Tablo 1.7 tanısı dondurmadan önce yapıldı.
- Kod: `src/deprem_isg/tahmin.py` (Poisson imputasyon A/B, SDID, randomizasyon çıkarımı, MDE).

### 2026-12-22 — Plan donduruldu, analiz koşuldu
- **Plan v1:** `docs/on_analiz_plani_v1.md`, etiket `plan-v1`, SHA-256.
- **ML eki:** `docs/on_analiz_plani_v1_ek_ml.md`, etiket `plan-v1-ek-ml`.
- **Sonuçlar ve denetim:** birincil, ikincil, sağlamlık (80+ tanım) ve ML sonuçları üretildi. Tur 3a/3b/3c
  denetimleri hepsini doğruladı. Özet `reports/bulgular_ozeti.md`; sapmalar `docs/sapmalar.md`.
- **Makale (KSÜ JES):** `makale/build.py` (git dışı) ile dolduruldu.
  - Öz 171 sözcük, Abstract 200 sözcük (sınır 200).
  - Tablo 6: ML LOO-CV başarısı.
  - Alan yazını: Toyosawa 2011, Hino 2010, Itoh 2013, Delp 2009, Kalkan ve Gerdan 2025.
  - OSM atfı: Turhan 2022.
  - Çıktı: `Downloads/KSU-JES-deprem-isg-makale.docx` ve `.pdf` (12 sayfa).
- **Lisans:** kod MIT (`LICENSE`), içerik CC BY 4.0 (`LICENSE-data`), OSM/ODbL notu README'de.
- **SGK bilgi edinme başvurusu:** resmi form üzerine yazıldı, Ek-1 dilekçe, Ek-2 Excel talep tabloları.
  Dosyalar Downloads'ta ve masaüstünde. T.C. kimlik no yalnız PDF'te; başka yere yazılmaz.

### 2026-12-23…25 — Sunum, konuşma metni, masaüstü klasörü
- **Sunum (Artifacts deck):** https://claude.ai/artifact/3f6vrxvV3tkJv233t9UiJF
  (slug `158431b9-8ffc-4532-b9a2-ce347916a8c4`).
- **Konuşma metni (Claude Docs):** https://claude.ai/artifact/8ygSFqZ66B7nQJPKmNeK2D
  (doc `4099ecb8-e79b-44d3-95ea-e6b707bc40e6`, gövde `fa97b926-d501`).
- Dil, Wikipedia "Signs of AI writing" maddelerine göre sadeleştirildi; teknik ve akademik üslup. Süre 10 dakikaya
  göre ayarlandı.
- **Tur 4 denetimi** (eleştirmen + savunucu + hakem, opus): karar **küçük düzeltme**, 14 zorunlu madde
  (`reviews/tur4_hakem.md` §5). Ana sonuç ayakta. Yeni bulgu: aktif sigortalı paydasıyla B = −0,003.
- **Masaüstü klasörü:** `C:\Users\samic\Desktop\Deprem-ISG Projesi\` (§4).

### 2026-12-30 — Yeniden adlandırma ve ML tahmin modülü
- **Ad değişikliği:** kullanıcı "Deprem-11 ismi kötü" dedi. Sunumda ve konuşma metninde "deprem bölgesi" yapıldı;
  iki panelli şekil yeniden çizildi.
  - Betik: scratchpad'de `isim/sekil1.py`; şekil masaüstünde `01_Sunum/kaynak/sekil1.png`.
  - **Makale, kod ve raporlarda hâlâ "Deprem-11" yazıyor.** Komşu-10 ve Donör-60 adları değişmedi.
- **Tahmin talebi:** kullanıcı "bizden tahmin isteniyor" dedi. Seçilen hedef il bazında **ciddi kaza sayısı**,
  ana ufuk 2027.
  - Ortak kod `src/deprem_isg/sayi_tahmin.py`; betikler `scripts/tahmin_2027.py` ve `scripts/deprem_olmasaydi.py`.
  - Rapor `reports/tahmin_2027.md` (tam ayrıntı burada).
  - **İlk tasarım (tek parça) başarısız oldu:** bütün ML modelleri naif kıyası kaybetti (WAPE %17–21). Neden:
    ulusal toplam 9 noktalık bir seri ve 2021'de %33 sıçrıyor.
  - **İki parçalı (hiyerarşik) tasarım:** Türkiye toplamı son düzeyde sabit tutulur, ML illerin ayrışmasını
    öğrenir. Rastgele orman 2 yıl WAPE %8,1, kıyas %8,6. 1 yıl sonrasında kıyası geçemiyor (%6,7'ye karşı %6,3).
  - **Sızıntı denetimi (kullanıcı sordu):** `kura_x_sonra` (2026'da açıklanan veri) ve sabit `deprem_bolgesi`
    göstergesi gelecek bilgisi taşıyordu; çıkarıldı. `egit_tahmin` içine bir assert eklendi.
  - **Hiç bakılmamış yıl testi:** 2025 model seçiminde kullanılmadı; o yılda model %7,6, kıyas %8,3.
  - **Tahmin:** 2026 → Türkiye 169.185, bölge 16.597. 2027 → Türkiye 169.412, bölge 16.622 (+%4,5).
    Sızıntılı ilk sürüm bölge için 17.487 (+%10) veriyordu.
  - **Deprem olmasaydı** (`reports/deprem_olmasaydi.md`): model yalnız ≤2022 veriyle eğitildi.
    - Gözlenen sayı tahminden 2023'te −%4,9, 2024'te +%8,0, 2025'te +%11,7 farklı (mekân plasebosu p ≈ 0,02–0,03).
    - Sigortalı artışına göre düzeltilince fark 2024'te −%1,7, 2025'te −%0,6.
    - Zaman plasebosu: deprem öncesi 2022'de de +%10,2 fark var. Sonuç durum 4 ile tutarlı.
- **Sunum ve konuşma metni güncellendi:**
  - slayt 11 `mltahmin`, slayt 12 `olmasaydi` eklendi;
  - "mutlak yük" slaytı (`yuk`) gizli yedeğe taşındı;
  - çıkarımlar 4. madde ML tahminiyle güncellendi;
  - sunum 16 slayt + 4 yedek; konuşma 1.060 kelime ≈ 9,2 dk (Docs rev 36);
  - Soru-cevap bölümüne "test verisi sızdı mı?" eklendi;
  - masaüstü PDF/DOCX/MD kopyaları yenilendi.

---

## 3. Temel sayılar (ezber kartı)

| Ne | Değer |
|---|---|
| A (paralel eğilim) | +0,068 (+%7,1), %95 RI [+0,003; +0,124], p 0,040 (koşullu test p 0,102) |
| B (doğrusal ön dönem eğilimi) | −0,055 (−%5,3), [−0,118; +0,037], p 0,280 |
| C SDID (eşlik eden) | +0,045, p 0,093 |
| ML orman / ortalama / lasso / gbm / ridge (θ, p) | +0,042 (0,212) / +0,064 (0,030) / +0,065 (0,034) / +0,030 (0,414) / −0,004 (0,801) |
| corr(orman, A) plasebo | 0,97 (SDID 0,89) |
| Ön dönem (2017→2022) | bölge +%48,1, Donör-60 +%14,0; göreli ≈ %5,5/yıl |
| MDE | ≈ %12 (ölüm ≈ %36); tur 4: kalıcılığa göre %10–25, %22 üstü etkiler dışlanır |
| Sağlamlık | 80+ tanımda A > 0 (+0,016…+0,098), B < 0 (−0,069…−0,003), hep durum 4 |
| Tahmin 2027 (iki parçalı RF) | Türkiye 169.412; bölge 16.622; 2 yıl WAPE %8,1 vs %8,6 |
| Deprem olmasaydı 2025 | +1.670 kaza (+%11,7); sigortalıya göre düzeltilmiş −%0,6 |
| Güç, eğilim kalıcılığına göre (sapma #11) | durum 1 için %80 güç: ρ=1 %9,7, ρ=⅓ %20,1, ρ=0 %25,5; τ ≥ 0,20 log her ρ'da dışlanır |
| Payda/ESAW duyarlılığı (sapma #10) | √(S_{t−1}S_t): A +0,099, B −0,019…−0,030; aktif payda B −0,003; g4+g5p A +0,063, B −0,069 |
| Sağlamlık θ_T aralığı | A +0,033…+0,098 (p 0,001–0,37), B −0,069…−0,003; θ_W satırları ayrı (A +0,016 / +0,078) |

Yorum yasakları: A'nın p 0,04'ü "etki var" değildir. B'nin eksi işareti "azalma" değildir. ML ormanı "etkiyi
dışladı" denmez. Tahmin modülü nedensel değildir.

---

## 4. Dosyalar nerede

**Depo `C:\Users\samic\deprem-isg`** (`.venv` burada; python-docx sistem python'unda)
- `data/processed/panel_il_yil.csv`: panel. Ham veri git dışında; bütünlük `data/raw/MANIFEST.sha256`.
- `src/deprem_isg/`: `panel.py`, `tahmin.py` (A/B/SDID/RI), `ml.py`, `sayi_tahmin.py` (yeni), `sgk.py`,
  `external.py`, `checks.py`.
- `docs/`: `on_analiz_plani_v1.md`, `on_analiz_plani_v1_ek_ml.md`, `sapmalar.md`, `proje_plani.md`.
- `reports/`:
  - sonuçlar: `bulgular_ozeti.md`, `sonuc_*.md/json`;
  - tahmin modülü: `tahmin_2027.md/csv/json`, `tahmin_2027_onem.csv`, `sekil_tahmin_2027.png`,
    `deprem_olmasaydi.md/csv/json`, `sekil_deprem_olmasaydi.png`.
- `reviews/`: tur1–tur4 denetim raporları (tur4 üçlüsü commit edilmedi).
- `makale/`: **git dışı**. `build.py`, `render.py`, `sekil_makale.py`, `yazar.json` (e-posta burada).

**Downloads:** `KSU-JES-deprem-isg-makale.docx/.pdf` (makalenin asıl kopyası), SGK başvuru dosyaları.

**Masaüstü `C:\Users\samic\Desktop\Deprem-ISG Projesi\`** (anlık görüntü; dizin `BENIOKU.md`)
- `01_Sunum`: sunum PDF, yedek slaytlar PDF, `kaynak/` (deck.json, css, 20 slayt html).
- `02_Konusma_Metni`: konuşma metni docx, pdf, md.
- `03_Makale`: makale ve KSÜ JES şablonu.
- `04_SGK_Basvurusu`: **T.C. no içerir, paylaşırken çıkar.**
- `05_Denetim_Raporlari`: tur4 raporları.
- `06_Proje_Deposu`: depo kopyası.
- `07_Tahmin_2027`: tahmin ve deprem olmasaydı raporları, tablolar, şekiller, betikler.

**Sunum kaynağı (geçici):** `C:\Users\samic\AppData\Local\Temp\claude\s\573917913011\scratchpad\deck\project\`.
Silinirse masaüstündeki `01_Sunum/kaynak/` kopyası kullanılır. Çevrimiçi sunumun son sürümü 1798662506-ac75.
PDF, scratchpad'deki `pdfdeck/build.py` + Chrome `--headless=new --print-to-pdf` ile üretilir.

---

## 5. Git

- 2027-01-01: tahmin modülü, tur 4 raporları, keşifsel betikler (`kesif_payda_esaw.py` sapma #10,
  `kesif_guc_kalicilik.py` sapma #11), manifest düzeltmesi (`external/geo/KAYNAK.md`), ad değişikliği ve
  bu DURUM.md commit edilip push edildi. pytest 131/131, manifest uyumlu, panel SHA değişmedi (d6325c2c…).
- `makale/` git dışı (yazar.json e-posta içerir). Yeni makale betikleri: `sekil1_makale.py`, `sekil3_makale.py`;
  `build.py` yedeği `makale/eski/build_2026-12-22.py`.
- Kullanıcı istemeden commit ya da push yapılmaz. Commit mesajına **Claude Co-Authored-By satırı eklenmez.**

---

## 6. Sıradaki adımlar (öncelik sırasıyla)

> **2027-01-01 kullanıcı kararları:** (a) "Deprem-11" → "deprem bölgesi" makale + kod + raporlarda (dondurulmuş
> plan metinleri hariç); (b) ML tahmin modülü makaleye "keşifsel, plan dışı" bölüm olarak eklenecek; (c) iş bitince
> pytest → commit → push (Co-Authored-By yok); (d) "sürücüyü kaldır" isteği bu projeyle ilgili değil, kapandı.
> **Yapıldı (2027-01-01):** aşağıdaki 1, 2, 3, 4 ve 5 numaralı maddeler tamamlandı. Sırada kalan: 6 ve 7.
> Sunum ve konuşma metni bu oturumda değişmedi (makaleye eklenen güç/payda cümleleri sunuma istenirse taşınır).

1. **Kullanıcıya sor, bekleyen belirsizlik:** "sürücüyü de kaldır rapordan" isteği hangi rapor ve hangi "sürücü"
   için? Cevap gelmedi; muhtemelen bu projeyle ilgili değil (İzeltaş/KSÜNOM tanıtım PDF'i olabilir).
2. **Makaleye tur 4 hakeminin 14 zorunlu düzeltmesi** (`reviews/tur4_hakem.md` §5, ≈ 1 iş günü):
   - 6331 md. 2/2-b aktarımı + RG 28339 atfı;
   - `make_manifest.py --write` → pytest 130/130 → Tablo 2;
   - "bu kestiricilerle ilk tahminden önce" ifadesi Öz, Abstract, Katkı ve Tartışma'ya;
   - güç cümlesi (%10–25, %22 üstü dışlanır) + betik + sapma #11;
   - payda zamanlaması duyarlılığı + sapma #10;
   - kayıt dışı ve geçici koruma sınırlılığı;
   - "en sık" ifadesinin çıkarılması + bileşim cümlesi;
   - ESAW = g4 + g5p;
   - "bağımsız denetim" → "ayrı YZ oturumlarında";
   - SDID ağırlıkları (52 il, etkin 39);
   - θ aralıklarının ayrılması;
   - "büyüklüğe koşullu";
   - göç ölçüsünün adı;
   - Komşu-10 yuvarlama (855,5 / 16,6), Tablo 6 notu, Eşitlik 3, Şekil 2 yazı tipi;
   - ardından PDF'i yeniden üret ve **her sayfayı render edip kontrol et**.

   Bu sırada makalede "Deprem-11" → "deprem bölgesi" değişikliği de yapılabilir (kullanıcıya sor).
   Makaleyi yeniden üretmeden önce Downloads'taki .docx'in elle düzenlenip düzenlenmediğini metin farkıyla kontrol
   et.
3. **Makaleye ML tahmin bölümü** (2027 tahmini + deprem olmasaydı) eklensin mi? Kullanıcıya sor. Eklenirse Öz
   200 sözcük sınırına dikkat; bölüm "keşifsel, plan dışı" diye etiketlenmeli.
4. **Commit:** kullanıcı isterse tahmin modülü, tur4 raporları ve DURUM.md commit + push edilir (Co-Authored-By yok).
   Commit öncesi `pytest` çalıştır; `sayi_tahmin.py` doctest'i geçiyor.
5. **Kod ve raporlarda ad değişikliği** (Deprem-11 → deprem bölgesi) yalnız kullanıcı isterse. Dondurulmuş plan
   metinlerine dokunulmaz.
6. **SGK cevabı gelirse** (il × ay, il × sektör kaza, deprem anı ölümleri): yeni analiz planı eki yazılır ve
   dondurulur, sonra koşulur.
7. **Sunum provası:** konuşma 9,2 dk. Süre aşılırsa önce Slayt 4 ve Slayt 13 kısaltılır.

### Kullanıcının SGK'dan istediği veriler
1. il × NACE × yıl (2017–2025) kaza (5+ gün) ve ölüm.
2. il × ay (2022–2024) kaza ve ölüm.
3. Deprem anında iş kazası sayılan ölümler, il bazında.
4. Tanım soruları: il atama kuralı, stajyer dahil mi, 2018 kırılımı, Tablo 1.10 referans ayı.
5. Aylık bülten il × ay sigortalı, 2022–2025.
6. (isteğe bağlı) TÜİK iç göç 2016–2021.

---

## 7. Komutlar

```
.venv/Scripts/python scripts/build_panel.py              # panel
.venv/Scripts/python -m pytest                           # testler
.venv/Scripts/python scripts/make_manifest.py --check    # ham veri bütünlüğü
PYTHONIOENCODING=utf-8 .venv/Scripts/python scripts/tahmin_2027.py       # 2026/2027 tahmini (~2 dk)
PYTHONIOENCODING=utf-8 .venv/Scripts/python scripts/deprem_olmasaydi.py  # deprem olmasaydı (~1 dk)
cd makale && ../.venv/Scripts/python sekil_makale.py     # makale şekli
python build.py ~/Downloads/KSU-JES-Sablon.docx <çıktı.docx> sekil1.png && python render.py <çıktı.docx>   # sistem python'u
```

## 8. Kalıcı kurallar (kullanıcı tercihleri)
- ML merkezli anlatı; dondurulmuş karar kuralı (A ∧ B) değiştirilmez, yeni analizler "keşifsel" diye etiketlenir.
- Kararlar yeniden tartışılmaz: 11 il (Elazığ dahil), `kaza_g5p`, SDID kural dışı, Komşu-10 analiz dışı.
- Kaynağa yalnız okunan metinde görülen iddia atfedilir.
- PDF teslimden önce her sayfa render edilip kontrol edilir.
- Sınırlılıklar (yayımlanmayan veri dahil) ilk sorulduğunda açıkça söylenir.
- Resmi metinlerde resmi ve güçlü dil kullanılır; yapay, süslü dil kullanılmaz.
- T.C. kimlik no ve e-posta dosyalara ya da hafızaya yazılmaz (e-posta yalnız git dışı `makale/yazar.json`'da).
- Ağır denetim işleri opus ajanlarla yapılır.

## 9. Açık sorular / riskler
- 2023 ölüm sıçraması: deprem anında ölen çalışanlar iş kazası sayıldı mı? (SGK'ya soruldu)
- Tablo 1.11 sigortalı sayısının referans ayı (yıl sonu mu, yıllık ortalama mı) metaveride yok.
- Ulusal 2022→2023 sigortalı düşüşü (17,33 → 16,41 milyon): tanım değişikliği mi?
- Küçük teknik borç: A-04 `nace_rev_b1` sabit kodlu; H-19 sözlük notu (ESAW g4 + g5p).
