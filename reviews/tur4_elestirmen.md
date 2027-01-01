# Denetim tur 4 — ELEŞTİRMEN raporu (proje + makale)

- **Tarih:** 2026-12-23
- **Rol:** Eleştirmen (hakemli dergi hakemi; nedensel çıkarım / resmî istatistik). Bu raporu ayrı bir savunucu
  yanıtlayacak, hakem karar verecek. Her bulgu dosya:satır, makale sayfası ya da komut çıktısıyla verilmiştir.
- **Denetlenen:** `C:\Users\samic\deprem-isg` (son commit `7dbb99d`, çalışma ağacı temiz; `makale/` git dışı) ve teslim
  nüshası `C:\Users\samic\Downloads\KSU-JES-deprem-isg-makale.pdf` (12 sayfa, 2026-12-22 15:43), onu üreten
  `makale/build.py`.
- **Kapsam dışı (kullanıcı kararı, yeniden tartışılmadı):** 11 illik tedavi grubu (Elazığ dahil), birincil sonucun
  `kaza_g5p` olması, SDID'in karar kuralı dışında kalması, ML'in birincil kuralı değiştirmemesi. Bunlara yalnız
  makalede yanlış/eksik beyan edildikleri yerde değinildi.
- **Önceki turlar:** `reviews/tur1_*`–`tur3c_*` okundu. Kapatılmış bulgular tekrarlanmadı; yalnız hâlâ açık olan ya da
  makaleye taşınmamış olanlar, kaynağı belirtilerek anıldı.

## 0. Bu turda yaptığım bağımsız hesaplar

Betikler proje dışında, scratchpad'de; proje dosyalarına yazılmadı.

| # | Ne | Sonuç |
|---|---|---|
| H1 | `pytest` (proje `.venv`) | **129 geçti, 1 kaldı** (`tests/test_saglamlik.py::test_manifesto_uyumlu`) → E-01 |
| H2 | `scripts/make_manifest.py --check` | `1 fark: ('external/geo/KAYNAK.md', 'a25681c0…')` → E-01 |
| H3 | Plan ve ML eki SHA-256 (LF) | `9f13c082…` ve `7fc1b166…`: `.sha256` dosyaları ve `scripts/tahmin.py` sabitiyle **aynı** |
| H4 | A ve B imputasyonu `statsmodels` GLM ile sıfırdan (il + yıl kuklaları, offset log sigortalı, yalnız tedavisiz gözlemler) | A: 2023 −0,0511 / 2024 +0,0434 / 2025 +0,0936, **θ_T +0,0685**; B: −0,0937 / −0,0530 / −0,0565, **θ_T −0,05473**, eğilim 0,05378. `reports/sonuc_birincil.json` ile 5. ondalığa kadar **aynı**. SDID `tahmin.sdid_agrega` +0,04480 = JSON. |
| H5 | Tablo 3 ve metindeki grup hızları paneldeki Σ/Σ ile | Deprem-11 ve Donör-60'ın bütün hücreleri **aynı**; Komşu-10'da iki yuvarlama farkı (E-20). 2017→2022: 453,7 → 672,1 ve 867,7 → 989,2 **aynı**. |
| H6 | Tablo 4 toplamları | 518.009 ve 432.828 (+839 = 433.667) **aynı** |
| H7 | Tablo 5, 6, 7 ve heterojenlik/sağlamlık sayıları `reports/*.md` ile | **aynı** (ayrıntı §4) |
| H8 | Payda stok–akış duyarlılığı: maruziyet = √(Aralık_{t−1}·Aralık_t) | A **+0,0985** (+0,030), B **−0,0185** (+0,036) → E-02 |
| H9 | Sapma #5 regresyonu 10.000 plasebo çekilişinde yeniden (B eğilimi her çekilişte yeniden kestirildi; 5 dk 27 s) | A = 0,0002 + 0,8195·e (artık SD 0,0287, R² 0,19); B = −0,0014 − 1,5014·e (artık SD 0,0326, R² 0,38); Deprem-11 eğilimi 0,05364, yüzdelik %99,94. tur3a S3-03 ile **aynı**. |
| H10 | H9'dan karar kuralının eğilime koşullu işletim özellikleri (normal yaklaşım, keşifsel) | τ = 0'da P(durum 4) ≈ **0,93**; durum 1 için %80 güç τ ≈ **0,17** (+%19) → E-03 |
| H11 | Ön dönem kirlenmesi (Sivrice, COVID) | Eğilim: tümü 0,0536; Elazığ hariç 0,0581; Elazığ+Malatya hariç 0,0579; 2020–21 hariç 0,0558; 2020–21 hariç A +0,0665, B −0,0703 → E-13 (etki küçük) |
| H12 | Ulusal sektör hızları (`data/processed/sektor_ulusal_grup.csv`) | inşaat 5+ kaza 991/100 bin (2022), inşaat dışı toplam 936, imalat 1.915 → E-05 |
| H13 | 13 DOI Crossref API ile | 13/13 künye (yazar, dergi, cilt, sayı, sayfa, yıl) **doğru**; ayrıntı §4.3 |
| H14 | 6331 sayılı Kanun md. 2 (mevzuat.gov.tr PDF metni) | md. 2/2-b: "Afet ve acil durum birimlerinin müdahale faaliyetleri." → E-07 |
| H15 | Git push zamanları (`git reflog origin/main`) | plan-v1 `b95edbe` 22:33:31'de push edildi, sonuçlar 23:19:52'de (güçlü yan). ML eki `10ba768` ayrı push edilmedi → E-16 |

## 1. Bulgu özeti

| ID | Şiddet | Başlık |
|---|---|---|
| E-01 | **P1** | Test paketi ve veri hattı şu anda kırık; makale Tablo 2'deki "130 / 130 geçti" yanlış |
| E-02 | **P1** | Payda Aralık stoku, pay yıllık akım: yeniden yapımdaki hızlı istihdam artışı θ'yı aşağı çekiyor (≈ −0,03); makalede yok |
| E-03 | **P1** | Bilinen ön dönem eğilimiyle karar kuralı sıfır etkide ≈ %93 olasılıkla "durum 4" veriyor; makaledeki "%12'nin altındaki artışı saptayamaz" güç cümlesi iyimser |
| E-04 | **P1** | "Tahminden önce dondurulmuş plan" söylemi öz ve tartışmada abartılı; görülmüş sonuçlar özde yok |
| E-05 | **P1** | Birincil sonuçta inşaat ulusal olarak daha riskli değil (hız oranı 0,97–1,06): bileşim kanalının "küçük" çıkması mekanik; giriş bu sonuç için yanlış motivasyon veriyor |
| E-06 | **P1** | Kayıt dışı ve geçici koruma altındaki işgücü kapsam dışı; kestirim hedefi ve sınırlılık bunu söylemiyor |
| E-07 | **P1** | 6331 sayılı Kanun md. 2/2-b yanlış aktarılmış |
| E-08 | **P1** | "5+ gün, ESAW'a en yakın tanım" iddiası projenin kendi denetimiyle çelişiyor (ESAW ≈ g4 + g5p) |
| E-09 | **P1** | "Bağımsız denetim / bağımsız olarak yeniden hesaplanmış" ifadesi YZ oturumları için fazla güçlü; "aynı bulunmuştur" tam doğru değil |
| E-10 | P2 | Sağlamlık sayısı şişirilmiş ve belgeler arasında tutarsız ("80'i aşkın" / "30'u aşkın"); aralık başka bir kestirim hedefini karıştırıyor |
| E-11 | P2 | Koşullu RI büyüklüğe koşulluyor, eğilime değil; eğilime koşullu keşifsel değerlerin belirsizliği verilmemiş |
| E-12 | P2 | "SDID birim ağırlıkları neredeyse eşittir" sayılarla çelişiyor |
| E-13 | P2 | Ön dönem ve donör kirlenmeleri (2020 Sivrice, COVID, 2018–19 kriz, İzmir 2020 ve Düzce 2022 depremleri) makalede yok |
| E-14 | P2 | "Göç şoku en büyük 10 il" adlandırması yanıltıcı (tur3b S3b-06 açık) |
| E-15 | P2 | "Mutlak kaza yükü arttı" politika cümleleri, eğilim düzeltmesinde kaybolan bir farka dayanıyor (S3b-05 kısmen açık) |
| E-16 | P2 | ML ekinin dondurulması dışarıdan zaman damgalı değil; makale "aynı yolla" diyor |
| E-17 | P2 | Yeniden üretim kırılgan: dondurulmuş plasebo dağılımları depoda yok, SHA kapısı bit düzeyinde eşitlik istiyor; makale sayıları elle yazılmış |
| E-18 | P2 | Eskimiş belgeler: README, veri sözlüğü (A-06, A-08 açık), depo adı |
| E-19 | P2 | Lisans: CC BY 4.0 kapsamındaki panelde ODbL'li `komsu1` ayrıştırılmamış; SGK yeniden kullanım koşulu belgelenmemiş |
| E-20 | P2 | Biçim/sunum: Eşitlik 3'te "Etki", Şekil 2 yazı tipi, Tablo 6 notu, Komşu-10 yuvarlamaları |

**Sayım: P0 = 0, P1 = 9, P2 = 11.**

---

## 2. Bulgular (ayrıntı)

### E-01 — Test paketi ve veri hattı şu anda kırık; makale Tablo 2 yanlış (P1)

**Kanıt.**
- `cd C:\Users\samic\deprem-isg && .venv/Scripts/python -m pytest -p no:cacheprovider -rA` → 129 `PASSED`, 1 `FAILED`:
  `tests/test_saglamlik.py:103 assert diff_manifest() == []` → `Left contains one more item: ('external/geo/KAYNAK.md',
  'a25681c0cd54a0ad25ec7bb24db802659fb6071c0eb8498c51bf1f7b7b8b976c')`.
- `.venv/Scripts/python scripts/make_manifest.py --check` → `1 fark`.
- Nedeni: `data/raw/external/geo/KAYNAK.md` 2026-12-22 12:52'de commit `72c7ef5` ile eklendi; `data/raw/MANIFEST.sha256`
  güncellenmedi (son değişikliği `764b52a`, 2026-12-18).
- `scripts/build_panel.py:54–57`: manifest farkı varsa "çıktı yazılmadı". Yani README "Hızlı başlangıç"ın 2. ve 3.
  adımları, temiz klonda ham veri eksiksiz indirilse bile **panel üretmez**.
- Makale s. 4 Tablo 2 (`makale/build.py:379`): "Birim testleri … 130 | 130 geçti". PDF 15:43'te, kırılma 12:52'de oluştu;
  teslim anında iddia yanlıştı. Makale s. 3: "tek bir dosya bile farklıysa çıktı üretmez" iddiası doğru, ama tam da bu
  yüzden hat şu an çalışmıyor.

**Neden önemli.** Makalenin üç katkısından biri "yeniden üretilebilir ve otomatik kontrollerle doğrulanmış panel".
Okurun ilk denemesi hata verir ve Tablo 2 doğrulanamaz.

**Öneri.** `make_manifest.py` ile manifesti güncelleyin (ya da `KAYNAK.md` dosyalarını manifest dışı tutun; diğer
klasörlerdeki `KAYNAK.md`'lerin nasıl ele alındığına bakın), testi yeniden koşun, Tablo 2'yi komut çıktısından
doldurun.

### E-02 — Payda stoku ile pay akımı uyuşmuyor; yeniden yapım döneminde θ aşağı yanlı olabilir (P1)

**Kanıt.**
- `docs/veri_sozlugu.md:57`: `sigortali` = "4/1-a zorunlu sigortalı sayısı, **Aralık**". Referans ayı kaynakta
  doğrulanamadı (`reviews/tur2_veri_hatti.md:74` V2-19, `:88` A-08: "'Aralık' ifadesi kaynakta yok"). Hangisi doğru
  olursa olsun makalede yazmıyor (`makale/build.py`'de "Aralık", "stok", "yıl sonu" sigortalı için yok; yalnız nüfus
  için "2022 yıl sonu", satır 578).
- Stok–akış sorunu tur 1'de yalnız 2023 için konmuştu (`reviews/tur1_nedensel.md:16,29` N05; `tur1_resmi_istatistik.md:222`).
  Ancak sorun **sonuç döneminde** de var. Toplam zorunlu sigortalı Δlog (H4 betiği):

  | Yıl | Deprem-11 | Donör-60 | Fark |
  |---|---|---|---|
  | 2022 | +0,063 | +0,070 | −0,007 |
  | 2024 | **+0,076** | +0,003 | **+0,073** |
  | 2025 | +0,042 | +0,017 | +0,025 |

  Payda yıl sonu stoku, pay ise yıl boyunca gerçekleşen kazaysa, hızla büyüyen bir ilde maruziyet fazla, hız eksik
  ölçülür; fark yaklaşık yıllık büyüme farkının yarısı kadardır.
- Duyarlılık (H8; maruziyet = √(S_{t−1}·S_t), yalnız nokta tahmini, RI yeniden kurulmadı):
  A **+0,0685 → +0,0985**, B **−0,0547 → −0,0185**. B'nin büyüklüğünün yaklaşık üçte ikisi bu tek ölçüm varsayımına
  bağlı. Deprem-11'in ön dönem eğilimi bu paydada 0,0536 → 0,0498 (az değişiyor).

**Neden önemli.** Sorun tedavi ile ilişkili (yeniden yapım istihdamı hızla büyütüyor) ve büyüklüğü (≈ 0,03) tahminlerle
aynı düzeyde. Karar durumu değişmiyor (işaretler hâlâ ayrışıyor), ama okurun "B ≈ −%5" algısı ve A'nın +%7'si
paydanın zamanlamasına duyarlı. Makalenin sınırlılıklar paragrafı (s. 10) yalnız EYT ve göçü sayıyor.

**Öneri.** (i) Payda tanımını ve referans ayını (ya da "doğrulanamadı" notunu) Yöntem'e yazın. (ii) Ardışık Aralık
stoklarının geometrik ortalamasıyla bir duyarlılık satırını **keşifsel** etiketle, sapma kaydına girerek raporlayın.
(iii) SGK'dan istenen il × ay sigortalı verisi (DURUM veri 5) gelirse yıllık ortalama maruziyetle yeniden hesaplayın.

### E-03 — Karar kuralı, bilinen eğilim altında neredeyse kesin "belirsiz" verir; makaledeki güç cümlesi iyimser (P1)

**Kanıt.**
- Plan §6 (`docs/on_analiz_plani_v1.md:170–171`): "Bu MDE'ler … Deprem-11'in ön dönem eğiliminden doğabilecek
  yanlılığı … içermez." Makale bu uyarıyı taşımıyor. Makale s. 6: "karar kuralı, ciddi kazadaki %12,1'in (0,114 log)
  altındaki bir artışı %80 olasılıkla saptayamaz" (`build.py:509`); s. 10 ve s. 11'de aynı.
- H9–H10 (keşifsel; sapma #5'teki regresyonun artık dağılımı ve normal yaklaşımla): etkisiz ama Deprem-11 eğilimli bir
  grupta A ~ N(+0,044; 0,029), B ~ N(−0,082; 0,033). Sabit etki τ eklendiğinde:

  | τ (log) | P(durum 4) | P(B anlamlı +) | P(A anlamlı +) |
  |---|---|---|---|
  | 0 | **0,93** | 0,00 | 0,23 |
  | 0,05 | 0,84 | 0,00 | 0,84 |
  | 0,082 | 0,50 | 0,03 | 0,98 |
  | 0,114 (raporlanan MDE) | 0,16 | **0,17** | 1,00 |
  | 0,15 | 0,02 | 0,56 | 1,00 |
  | 0,17 | 0,00 | **0,78** | 1,00 |

  B'nin kritik değeri plasebo q₀,₉₇₅ = +0,0633 (`data/interim/plasebo/B_imp.npy`).
- Okuma: (a) Etki yokken "durum 4" olasılığı ≈ %93. (b) "Etki var" (durum 1) için %80 güç ≈ τ 0,17 (+%19)
  gerektirir; 0,114'te bu olasılık ≈ %17. (c) Etkisiz ama eğilimli bir grupta A'nın %5'te anlamlı çıkma olasılığı
  ≈ %23. Yani A'nın p = 0,040'ı sıfır etkiyle uyumlu.

**Neden önemli.** "Tasarım %12'nin altındaki artışları saptayamaz" cümlesi okura %12'nin üstündeki artışların
yakalanacağı izlenimini verir. Değiştirilebilir plasebo altında bu doğru, bu panelin gerçek eğilim yapısında doğru
değil. Ayrıca "belirsiz" sonucu bilgi taşıyan bir bulgu olarak değil, tasarımın neredeyse kaçınılmaz çıktısı olarak
okunmalı (bkz. E-04).

**Öneri.** Güç cümlesini iki katmanlı yazın: "Değiştirilebilirlik altında MDE 0,114; Deprem-11'in ön dönem eğilimi
altında (keşifsel) etkisiz bir grupta kural ≈ %93 olasılıkla durum 4 verir ve 'etki var' için ≈ %19'luk bir artış
gerekir." Sapma kaydına keşifsel olarak ekleyin.

### E-04 — "Önceden dondurulmuş plan" söylemi öz ve tartışmada abartılı (P1)

**Kanıt.**
- Plan §0 (`on_analiz_plani_v1.md:13–19`): plan veriler incelendikten sonra yazıldı; `kaza_g5p`'nin eğilimsiz +0,183 ve
  eğilimli −0,052 tahminleri görüldükten **sonra** birincil sonuç seçildi; "A ve B'nin işaretlerinin ayrışması büyük
  olasılıkla önceden bilinmektedir". Makale Yöntem'de (s. 4) bunu dürüstçe yazıyor.
- Ama Öz (s. 1, `build.py:229`): "kestiriciler, randomizasyon çıkarımı ve yorum kuralı **etki tahmininden önce**
  dondurulmuş bir analiz planında belirlenmiştir". Abstract (`build.py:244`): "**frozen before estimation**". Tur 1'de
  etki tahmini yapılmıştı; doğru ifade "plandaki kestiricilerle tahminden önce" olur. Öz, birincil sonucun tahminler
  görüldükten sonra seçildiğini hiç söylemiyor.
- Tartışma (s. 10, `build.py:704`): "Yorum kuralının tahminden önce yazılmış olması **bu seçeneği ortadan
  kaldırmıştır**." Kural, iki kestiricinin işaretlerinin ayrışacağı bilinirken yazıldı ve E-03'e göre bu eğilim altında
  ≈ %93 olasılıkla durum 4 verir. Kural seçeneği kaldırmıyor; sonuç zaten büyük ölçüde belliydi.
- Katkı paragrafı (s. 2–3): "etki tahmininden önce bir analiz planı yazılıp dondurulmuş" (aynı sorun).

**Neden önemli.** Okurun çoğu yalnız özü okur. Ön-kayıt dili, sonucun bağımsız bir doğrulama gibi algılanmasına yol
açıyor; ancak bu çalışmada dondurmanın koruduğu şey hesap ayrıntılarıdır (RI, Holm, sağlamlık listesi), sonucun yönü
değil.

**Öneri.** Öz: "…planda, bu kestiricilerle ilk tahminden önce belirlenmiştir; birincil sonuç değişkeni ilk veri
denetimindeki iki basit tahmin görüldükten sonra seçilmiştir" (İngilizce öz şu an 200 sözcükte, başka bir cümle
kısaltılmalı). Tartışma cümlesi: "…kural, sonradan tek bir kestiricinin seçilmesini engeller; ancak iki kestiricinin
işaretlerinin ayrışacağı plan yazılırken büyük olasılıkla biliniyordu."

### E-05 — Birincil sonuçta inşaat ulusal olarak daha riskli değil; bileşim kanalı mekanik olarak ≈ 0 (P1)

**Kanıt (H12, `data/processed/sektor_ulusal_grup.csv`, 100 bin sigortalı başına):**

| Yıl | Grup | 5+ gün kaza | Ölüm | 1.000 ciddi kaza başına ölüm |
|---|---|---|---|---|
| 2022 | inşaat | 991 | 23,3 | 23,5 |
| 2022 | inşaat dışı toplam | 936 | 7,1 | 7,6 |
| 2022 | imalat | **1.915** | 7,1 | 3,7 |
| 2024 | inşaat | 994 | 27,7 | 27,9 |
| 2024 | inşaat dışı toplam | 1.021 | 9,2 | 9,0 |
| 2024 | imalat | **2.200** | 11,5 | 5,2 |

- Ciddi kazada inşaat / diğer oranı 2022'de **1,06**, 2024'te **0,97**. İnşaat payı +8,7 puan artsa da ulusal hızlarla
  bileşim katkısı sıfıra yakın çıkmak zorunda. θ_T − θ_W = +0,023 / +0,001 (s. 9) bir bulgu değil, ulusal hız
  yapısının sonucu. Tartışma (s. 10, `build.py:720`) küçüklüğü yalnız "ulusal hızlar Deprem-11'i de içerir" diye
  açıklıyor; asıl neden yazılmamış.
- Giriş (s. 2, `build.py:278`): "İnşaat, iş kazalarının hem **en sık** hem en ağır sonuçlandığı sektörlerden biridir",
  dayanak yalnız ölüm oranı (3,0–3,3 kat). Projenin kendi verisinde ciddi kaza hızı imalatta inşaatın yaklaşık iki katı.
- İnşaatta 1.000 ciddi kaza başına ölüm imalatın 5–6 katı. Bu fark, inşaatta ölümcül olmayan kazaların eksik
  bildirildiğiyle uyumludur (kanıt değildir). Öyleyse `kaza_g5p`, inşaattaki risk değişimine zayıf duyarlı olabilir.

**Neden önemli.** Araştırma sorusunun ikinci yarısı ("farkın ne kadarı sektör bileşiminden") bu veriyle yalnız
mekanik bir yanıt alabilir. Giriş, okurda bileşimin ciddi kaza hızını belirgin artıracağı beklentisi kuruyor.
(Birincil sonuç seçimi eleştirilmiyor; sorun bu özelliğin beyan edilmemesi.)

**Öneri.** Yöntem ya da Bulgular'a bir cümle ve küçük bir tablo: ulusal ciddi kaza hızı inşaatta diğer sektörlerle
aynı düzeyde, bu yüzden θ_T − θ_W tanım gereği küçük. Girişteki "en sık" ifadesini ölüm için sınırlayın. Sınırlılıklara
inşaatta ölümcül olmayan kazaların eksik bildirilme olasılığını ekleyin.

### E-06 — Kayıt dışı ve geçici koruma altındaki işgücü kapsam dışı; makalede yok (P1)

**Kanıt.**
- Pay ve payda yalnız 4/1-a kayıtlı sigortalılar (makale s. 3). Tur 1 bunu açıkça işaretlemişti:
  `reviews/tur1_nedensel.md:65` ("kayıt dışı işçilerin kazası hiç bildirilmiyorsa aşağı yanlı olur"), `:175` ("Geçici
  koruma altındaki Suriyeli nüfus oranı … Hatay, Gaziantep, Kilis ve Şanlıurfa'da yüksek … kayıtsız kazalar SGK'ya
  girmez"). Plan §13'te ve makalede karşılığı yok: `makale/build.py`'de "kayıt dışı", "Suriye", "geçici koruma" geçmiyor.
- Makale girişte Delp vd.'yi (2009) kayıt dışı göçmen gündelikçilerin korumasızlığı için anıyor (s. 2), ama aynı
  mekanizmanın bu tasarımı nasıl etkilediğini tartışmıyor.

**Neden önemli.** Yeniden yapım işgücünün kayıt dışı payı tedavi illerinde yüksek ve zamanla değişken olabilir.
Kestirim hedefi "yeniden yapımın iş kazası riskine etkisi" değil, "kayıtlı 4/1-a çalışanları arasında SGK'ya bildirilen
ciddi kaza hızına etkisi"dir. Kayıt dışı kazalar sisteme girmiyorsa etki sıfıra doğru, kayıt dışı çalışanın kazası
kayıt sırasında bildiriliyorsa (pay var, payda yok) yukarı yanlı olur. Yön belirsiz, ama sınırlılık olarak zorunlu.

**Öneri.** Tahmin hedefini Yöntem'de "kayıtlı çalışanlar arasında bildirilen" diye adlandırın. Sınırlılıklara kayıt
dışılık ve geçici koruma altındaki işgücünü ekleyin. İsteğe bağlı keşifsel: Göç İdaresi il verisiyle Suriyeli nüfus
oranına göre il katmanı.

### E-07 — 6331 sayılı Kanun md. 2/2-b yanlış aktarılmış (P1)

**Kanıt.** Makale s. 2 (`build.py:298`): "6331 sayılı … Kanunu'nun 2/2-b maddesi **afet ve acil durumlarda Kanun
hükümlerinin uygulanmayacağını** belirtir". Kanun metni (mevzuat.gov.tr, `1.5.6331.pdf`, md. 2(2)): "Ancak aşağıda
belirtilen faaliyetler ve kişiler hakkında bu Kanun hükümleri uygulanmaz: … **b) Afet ve acil durum birimlerinin
müdahale faaliyetleri.**" Kaynakçada Kanun'a künye de yok.

**Neden önemli.** İstisna yalnız afet ve acil durum birimlerinin müdahalesini kapsar. Makaledeki ifade, deprem
bölgesindeki bütün işlerde (yeniden yapım dahil) İSG mevzuatının askıya alındığı izlenimini veriyor. Bu bir İSG
dergisinde ciddi bir hukuki hatadır.

**Öneri.** "…2/2-b maddesine göre Kanun, afet ve acil durum birimlerinin müdahale faaliyetlerine uygulanmaz; yeniden
yapım işleri bu istisnaya girmez." Kaynakçaya Resmî Gazete künyesini ekleyin (30.06.2012, 28339).

### E-08 — "5+ gün, ESAW'a en yakın tanım" iddiası projenin kendi denetimiyle çelişiyor (P1)

**Kanıt.** Makale s. 4 (`build.py:420`): "SGK kırılımları içinde ESAW 'üç günden uzun iş göremezlik' ölçütüne en yakın
tanım budur (Eurostat, 2013)." `reviews/tur2_veri_hatti.md:73` (V2-18): SGK Metaveri İK Tablo 2'ye göre ESAW'a "4" ve
"5 veya daha fazla" birlikte giriyor; "ESAW karşılığı büyük olasılıkla `kaza_g4 + kaza_g5p`; … 'ESAW ciddi kaza
tanımına en yakın kırılım' ifadesi yanıltıcı". Düzeltme `:86` A-06 olarak istendi; `docs/veri_sozlugu.md:41` hâlâ eski
metni taşıyor ve DURUM.md bunu "küçük teknik borç H-19" olarak açık tutuyor. Panelde `kaza_g4` sütunu var
(`veri_sozlugu.md:40`).

**Neden önemli.** Kaynağa dayandırılmış ama yanlış bir tanım cümlesi. Ulusal g4 payı g5p'nin ≈ %5–9'u olduğundan sayısal
etki küçük, ama hakemin kolayca yakalayacağı bir hata.

**Öneri.** "ESAW tanımı (≥ 4 gün) SGK'da 4 ve 5+ sütunlarının toplamına karşılık gelir; birincil sonuç 5+ ile daha
dar tutulmuştur." Sözlüğü (A-06) düzeltin. İsteğe bağlı keşifsel `kaza_g4 + kaza_g5p` satırı.

### E-09 — "Bağımsız denetim" ifadesi fazla güçlü (P1)

**Kanıt.**
- Makale s. 4 (`build.py:416`): "Bütün sonuçlar, analizden ayrı yürütülen üç denetim turunda **bağımsız olarak**
  yeniden hesaplanmış ve **aynı bulunmuştur**." Tablo 2: "Bağımsız denetim: …" iki satır. Denetimlerin aynı YZ aracının
  ayrı oturumları olduğu yalnız sondaki YZ beyanında (s. 11, parantez içinde) yazıyor.
- "Aynı bulunmuştur" sayısal yeniden hesap için doğru, ama denetimler eksik ve hatalı kalemler de buldu:
  `tur3b_saglamlik_denetimi.md:175` S3b-01 (plan §10.4 θ_W kolu yoktu), `tur3c_ml_denetimi.md:108` S3c-01 (**P0**,
  "etki saptanamadı" yorumu yanlış), `tur3a_sonuc_denetimi.md:81–82` (eksik raporlama). Bunlar düzeltildi (sapma #4, #8,
  #9), yani "denetim değişiklik getirmedi" değil, "denetim bulguları işlendi".

**Neden önemli.** Okur "bağımsız denetim" ifadesinden bağımsız insan ekiplerini anlar. Aynı modelin oturumları ortak
hata kalıplarını paylaşabilir. Ayrıca makalenin bütün sayıları elle yazılmış (`build.py`, JSON'dan okunmuyor; E-17).
Bu turda (H4–H7) ana sayılar bağımsız olarak tuttu, ama iddia biçimi yine de düzeltilmeli.

**Öneri.** "…yazarların gözetiminde ayrı YZ oturumlarında yürütülen üç denetim turunda yeniden hesaplanmış; sayısal
fark bulunmamış, eksik raporlama kalemleri tamamlanmıştır (sapma kaydı #4, #8, #9)." Tablo 2'de "Bağımsız" yerine
"Ayrı oturumda (YZ) denetim".

### E-10 — Sağlamlık sayısı şişirilmiş ve tutarsız; aralık başka bir kestirim hedefini karıştırıyor (P2)

**Kanıt.**
- Makale s. 11 (`build.py:746`): "Bulgular **80'i aşkın** sağlamlık sürümünde aynıdır." `reports/bulgular_ozeti.md:130–131`
  (önerilen öz metni): "**30'u aşkın**". 80'in 60'ı donör tek-çıkarımı (bir donörü bırakmak 60'lık havuzda önemsiz bir
  değişiklik). LOO-Elazığ ile OHAL-10 aynı analiz (`sonuc_saglamlik.md:19` ve `:31` aynı sayılar, aynı dağılım dosyası
  `5ea27b89…`; tur3b S3b-11 açık). Tek kestiricili Aort/Bort/Cil/A0'ın "durumu" yok, yine de sayıya giriyor.
- Makale s. 9 (`build.py:683–684`): "Önceden belirlenmiş sağlamlık sürümlerinin **tamamında** … A pozitif (**+0,016**
  ile +0,098)". Alt uç +0,016, θ_W'nin 2025 hariç sürümü (`sonuc_saglamlik.md:22`), yani ikincil bir kestirim hedefi;
  θ_T için en küçük A +0,033 (Gaziantep hariç). Aynı listede plan §10.8 A0 (+0,181) yok, ama "tamamında" deniyor.
  p aralığı "0,001–0,62"nin üst ucu da θ_W satırından.

**Öneri.** "11 tedavi tek-çıkarımı, 60 donör tek-çıkarımı ve 9 tasarım değişikliği" diye ayrı sayın, OHAL-10/LOO-Elazığ
çiftini birleştirin. θ_T ve θ_W aralıklarını ayrı verin. A0'ı "tamamında" cümlesine dipnotla ekleyin. Özet raporla
makaleyi aynı sayıya getirin.

### E-11 — Koşullu RI eğilime değil büyüklüğe koşulluyor; eğilime koşullu değerlerin belirsizliği yok (P2)

**Kanıt.**
- Makale s. 8: "Deprem-11'e özgü ön dönem eğilimi … %99,9'undan büyüktür. **Bu nedenle** A'nın p = 0,040'ı 'etki var'
  diye okunamaz: ön dönem **kaza toplamı** Deprem-11'e benzeyen 2.963 çekilişle yapılan koşullu testte A'nın p değeri
  0,102". Plan §5 (`on_analiz_plani_v1.md:144–146`) koşullu RI'yi ön dönem **toplam sayıya** göre tanımlıyor, eğilime
  göre değil. Gerekçe (eğilim) ile kanıt (büyüklüğe koşullama) birbirini tutmuyor.
- Eğilime koşullu keşifsel hesap (sapma #5) makalede "gözlenen değerler … beklentinin yaklaşık 0,025 log üzerindedir"
  diye, belirsizlik olmadan veriliyor (s. 8, `build.py:597`). tur3a S3-03 bu artıkların p'sini 0,43 ve 0,41 buldu; H9
  artık SD 0,029 / 0,033, z 0,85 / 0,83. p verilmeyince "+0,025, iki kestiricide aynı yönde" okuması bir etki
  tahminine benziyor.

**Öneri.** Koşullu RI cümlesini "büyüklük farkına karşı" diye ayrı verin; eğilim argümanını sapma #5 hesabına
bağlayın ve "(keşifsel; artıkların RI p'si ≈ 0,4; etkisiz bir grupla ayırt edilemez)" ekleyin.

### E-12 — "SDID birim ağırlıkları neredeyse eşittir" sayılarla çelişiyor (P2)

**Kanıt.** Makale s. 8 (`build.py:623`): "birim ağırlıkları neredeyse eşittir (etkin karşılaştırma ili sayısı 39)".
`reports/sonuc_birincil.json` → `C.omega`: 60 donörün **10'u 0** ağırlıkta, en büyük ω = 0,041 (eşit ağırlık
1/60 = 0,0167'nin 2,5 katı), etkin N = 38,97. "Neredeyse eşit" ifadesi plan §4.3'teki donör plasebolarından geliyor
(`on_analiz_plani_v1.md:120`), gerçek tahminden değil.

**Öneri.** "…birim ağırlıkları 60 ilin 50'sine yayılmıştır (etkin N 39; en büyük ağırlık 0,04)."

### E-13 — Ön dönem ve donör kirlenmeleri makalede yok (P2; sayısal etkisi küçük)

**Kanıt.**
- **2020 Sivrice depremi.** `reviews/tur1_nedensel.md:17` ve `tur1_hakem.md:103`: Elazığ (kısmen Malatya) ön dönemde
  tedavi gördü. Panel (H11): Elazığ inşaat sigortalısı 2019 9.538 → 2020 30.875 (3,2×), toplam sigortalı 66.764 →
  91.960. Plan §10.2 Elazığ'ı "(2020 Sivrice)" diye adlandırıyor; makalede "Sivrice" geçmiyor.
- **COVID-19 (2020–21)** beş ön dönem yılının ikisi; **2018–19 döviz krizi** ulusal inşaat sigortalısını −%38 düşürdü
  (`tur1_nedensel.md:42` N18, "COVID yılını çıkararak sağlamlık yapılır" önerisi plana girmedi). B'nin eğilimi bu
  yıllardan kestiriliyor. Makalede "COVID" geçmiyor.
- **Donör depremleri.** İzmir (30.10.2020 Sisam, Bayraklı'da yeniden yapım) ve Düzce (23.11.2022 Gölyaka) Donör-60'ta;
  Düzce SDID'in en büyük 10 donöründen biri (`sonuc_birincil.md:221`). Büyüklüğü bu turda hesaplanmadı.
- **Etki (H11, keşifsel):** Deprem-11 eğilimi tümünde 0,0536; Elazığ hariç 0,0581; Elazığ ve Malatya hariç 0,0579;
  2020–21 hariç ön dönemde 0,0558. 2020–21 hariç imputasyon A +0,0665, B −0,0703. **Ön dönem eğilimi bu
  kirlenmelerden gelmiyor.** Bu bulgu savunucunun lehinedir; sorun yalnız beyan.

**Öneri.** Yöntem ya da sınırlılıklara bir paragraf: Sivrice (Elazığ/Malatya), COVID ve 2018–19 krizi ön dönemde; bunlar
dışarıda bırakıldığında eğilim 0,054–0,058 (keşifsel, sapma kaydıyla). İzmir/Düzce donör olarak not edilsin.

### E-14 — "Göç şoku en büyük 10 il" adlandırması yanıltıcı (P2; tur3b S3b-06 açık)

**Kanıt.** Makale s. 9 (`build.py:683`): "göç şoku en büyük 10 ilin … çıkarılması". Sapma #1'in ölçüsü |Δ net göç hızı|;
seçilenler küçük, net göç **alan** iller (Gümüşhane, Çankırı, Kırıkkale, Bayburt, Ardahan …; `sonuc_saglamlik.md:24`).
Depremzede göçünü mutlak olarak en çok alan büyük iller (İstanbul dışında) listede yok. tur3b S3b-06 "Makalede
ölçüyü adıyla yazın" dedi; uygulanmamış.

**Öneri.** "2023 net göç hızındaki değişimin en büyük olduğu 10 donör il".

### E-15 — "Mutlak kaza yükü arttı" politika cümleleri eğilim düzeltmesine dayanıklı değil (P2; S3b-05 kısmen açık)

**Kanıt.** Bulgular (s. 10) doğru: sayım hedefinde A +0,170, B +0,014 (p 0,81), "ön dönem eğilimine göre düzeltildiğinde
kaybolur". Ama Tartışma (s. 10, `build.py:725`): "Sigortalı başına risk artmamış olsa bile … mutlak kaza yükü bölgede
artmıştır", Sonuç (s. 11, `build.py:748`): "yeniden yapım programlarında … mutlak kaza yükündeki artış … gözetilmelidir".
Betimsel olarak sayı arttı; karşı-olgusala göre artış yalnız A'nın varsayımında var. Ayrıca sayım hedefinde de
Deprem-11'in ön dönem eğilimi %99,7 yüzdelikte (`tur3b_saglamlik_denetimi.md:179`).

**Öneri.** "…mutlak kaza sayısı yükselmiştir; bu artış, istihdam artışıyla ve deprem öncesi göreli yükselişin uzantısıyla
uyumludur ve yeniden yapıma atfedilemez." Politika cümlesini buna göre yumuşatın.

### E-16 — ML ekinin dondurulması dışarıdan zaman damgalı değil (P2)

**Kanıt.** `git reflog show origin/main`: plan-v1 commit'i `b95edbe` **22:33:31**'de push edildi; birincil sonuçlar
(`62c8999`) **23:19:52**'de (`05a1d46` ile) push edildi. Bu, ana plan için GitHub sunucusunda bağımsız bir zaman sırası
sağlar (güçlü yan). ML eki ise `10ba768` (yerel 01:27:08), ML sonucu `d4e50e9` (yerel 01:28:20); ikisi birlikte
**01:28:30**'da push edildi. Ekin sonuçtan önce dondurulduğu yalnız yerel commit zamanına dayanıyor; aradaki süre 72 s.
Makale s. 4: ML eki "aynı yolla dondurulmuştur".

Ek not: ek plan, birincil sonuçlar görüldükten sonra yazıldı (beyan edilmiş) ve "ortalama" öğrenicisinin sonucu A'dan
(+0,068) zaten öngörülebilirdi (ek §6.3 corr 0,98).

**Öneri.** "ML eki ayrı bir etiketle dondurulmuştur; ana planın aksine sonuçtan önce uzak depoya gönderilmemiştir"
ya da cümleden "aynı yolla" ifadesini çıkarın.

### E-17 — Yeniden üretim kırılgan (P2)

**Kanıt.**
- `.gitignore`: `data/interim/` depoda yok. `scripts/tahmin.py:58–63`, plan §14'teki 15 `.npy` dosyasının **SHA-256**'sı
  tutmazsa çalışmayı reddediyor. Dağılımlar `float64` dizileri; başka bir BLAS, numpy ya da işletim sistemi
  son bitlerde farklı sonuç verebilir. O zaman sayısal olarak aynı bir yeniden üretimde bile birincil betik çalışmaz.
  Plan "birebir aynı çıkmalıdır" diyor (§14), ama bu platformlar arasında sınanmamış.
- Makale sayıları `makale/build.py` içinde elle yazılmış (`grep -c "0,068" build.py` → 6; JSON okuması yok). `makale/`
  git dışı (`.gitignore`), yani makale depodan üretilemez. Bu turda ana sayılar tuttu (H5–H7), ama ileride
  sürüklenme riski yüksek (E-10'daki "80/30" tutarsızlığı bunun örneği).

**Öneri.** 15 dondurulmuş `.npy`'yi (her biri ≈ 80 KB) depoya ya da sürümlü bir arşive (Zenodo) koyun ve SHA'yı orada
sabitleyin. Yeniden üretim kapısını "SHA ya da en büyük mutlak fark < 1e-10" yapın. Tablo hücrelerini JSON'dan
dolduran küçük bir adım ekleyin.

### E-18 — Eskimiş ve tutarsız belgeler (P2)

**Kanıt.**
- `README.md` "Yöntem": "Analiz planı: `docs/on_analiz_plani.md` (**taslak; ilk tahminden önce dondurulacak**)"; alt
  başlık "*Sentetik Fark-içinde-Farklar ve Poisson Olay Çalışması*" (SDID artık eşlik eden; birincil imputasyon).
- Depo adı (makale s. 11'deki URL): "…İnşaat Sektöründe Kazalarına Etkisi: Sentetik Kontrol Yaklaşımı". Çalışma inşaat
  sektörü kazasını ölçemiyor (il × sektör kaza yok) ve sentetik kontrol kullanmıyor.
- `docs/veri_sozlugu.md:41` (ESAW; A-06) ve `:57` ("Aralık"; A-08), tur 2'den beri açık.

**Öneri.** README'yi dondurulmuş plana ve sonuca göre güncelleyin; depo başlığını makale başlığıyla eşleyin (ya da
README'de not düşün); sözlüğün A-06 ve A-08 düzeltmelerini yapın.

### E-19 — Lisans ayrıştırması eksik (P2)

**Kanıt.** `LICENSE-data`: `data/processed/` bütünüyle CC BY 4.0; aynı dosya `komsu1`'in ODbL'li OSM verisinden
türetildiğini not ediyor, ama onu CC BY kapsamından çıkarmıyor. `komsu1`, `panel_il_yil.csv`'nin bir sütunu.
ODbL'nin "Derivative Database" paylaşım koşulu (4.4) uygulanır mı yoksa sütun "insubstantial" mi sayılır, bu turda
hukuken **doğrulanamadı**. SGK yıllıklarının yeniden dağıtım/türev koşulu da hiçbir `KAYNAK.md`'de yazmıyor
(**doğrulanamadı**). Eurostat yeniden kullanımı atıfla serbest. TÜİK için atıf koşulu var.

**Öneri.** `LICENSE-data`'ya: "`komsu1` sütunu ve `config/iller.csv` komşuluk bilgisi ODbL 1.0 kapsamındadır, CC BY 4.0
ona uygulanmaz." SGK/TÜİK kullanım koşullarının bağlantısını `KAYNAK.md`'lere ekleyin.

### E-20 — Biçim ve sunum (P2)

**Kanıt ve öneri.**
- Eşitlik 3 (s. 5, `build.py:448`): "Etki" matematik değişkeni gibi italik dizilmiş ("𝐸𝑡𝑘𝑖", PDF metin çıktısı); ya düz
  yazı ya da sembol (Δ%) kullanın.
- Şekil 1 serif, Şekil 2 sans-serif (DejaVu) yazı tipinde (s. 7–8 görüntüleri). Tek yazı tipi kullanın. Çözünürlük
  uygun: 300 dpi ve ≈ 343 dpi.
- Tablo 6 notu (s. 9): "Bu değerler … plan dondurulmadan önce hesaplanmıştır." Tablonun son sütunu (θ_T, p) dondurmadan
  **sonra** hesaplandı. "RMSE, MDE ve zamanda plasebo sütunları" diye sınırlayın.
- Tablo 3, Komşu-10: sonra hız 855,6 (panelden 855,548 → 855,5); 2023 inşaat payı 16,7 (16,649 → 16,6). Yuvarlamayı
  düzeltin.
- İngilizce öz sınırda (200 sözcük; benim sayımım satır sonu tirelemesiyle 201). E-04 düzeltmesi için yer açılmalı.
- Kaynakça sıralaması (aynı yazarda yeniden eskiye) şablonun "en son yayınlanmış en üstte" kuralına uygun; sorun yok.

---

## 3. Boyutlara göre ek değerlendirme

**Tasarım ve tanımlama.** Tanımlama tümüyle eğilim kalıcılığı varsayımına bağlı ve makale bunu açıkça söylüyor; bu
dürüstlük güçlü yan. Eksik olanlar: payda zamanlaması (E-02), kayıt dışılık (E-06), ön dönem kirlenmesinin beyanı
(E-13). Yayılma: yalnız birinci halka komşular dışarıda; büyük göç alan iller üzerinden yayılma yalnız İstanbul hariç
sürümüyle sınandı (A +0,069, B −0,046). Bu yeterli değil ama sonucu değiştirmesi beklenmez. SUTVA ve ulusal hızların
Deprem-11'i içermesi (θ_W) beyan edilmiş.

**İstatistik.** Kestiriciler ve RI kodu doğru (H4; `ri_aralik_kayma` sıra istatistiği tersine çevirmesi p testiyle
tutarlı, `tahmin.py:373–385`). Holm ailesi ve kestirici seçim kuralı dondurmadan önce sabitlenmiş. Başlıca istatistiksel
eksik, değiştirilemezlik altında hesaplanan MDE'nin gerçek eğilim yapısında iyimser olması (E-03).

**Plan bağlılığı.** Plan → rapor → makale izlenebilir. Dokuz sapma kayıtlı; sessiz sapma bulmadım. Plan SHA'ları tutuyor
(H3); ana plan, sonuçtan önce uzak depoya gönderilmiş (H15). Sorun bağlılıkta değil, özde ve tartışmadaki söylemde (E-04,
E-16).

**Kod.** Bağımsız `statsmodels` hesabı birincil A/B'yi 1e-5 düzeyinde üretti. Test paketi şu an 1 hatayla kırık (E-01).
Sessiz varsayımlar: SHA kapısı ve bit düzeyinde eşitlik (E-17), payda referans ayı (E-02).

**Veri.** Kaynak belgeleri (KAYNAK.md, MANIFEST) iyi. Açık kalanlar: sözlük A-06 ve A-08 (E-08, E-18), lisans
ayrıştırması (E-19). Yayımlanmamış ama gereken veriler (il × ay sigortalı, il × sektör kaza, kaza kapsamında stajyer
tanımı) makalede kısmen sayılıyor; il × ay **sigortalı** ihtiyacı (E-02) sınırlılıklarda yok.

## 4. Doğrulanan (sorun bulunmayan) noktalar

Hakemin dengesi için, kontrol ettiğim ve doğru bulduğum kalemler:

1. Öz/Abstract sayıları: %7,1 (e^0,0685 − 1), %0,3–%13,2, −%5,3, −%11,1–%3,8, %5,5/yıl (e^0,054 − 1), %12,5 → %21,1.
2. Tablo 3: Deprem-11 ve Donör-60 bütün hücreler; ölüm hızları; inşaat payları; metindeki %48,1 ve %14,0.
3. Tablo 4 bütün hücreler ve toplamlar; girişteki 518.009 ve 433.667.
4. Tablo 5 = `sonuc_birincil.md` + `sonuc_ml.md`; Tablo 6 = `ml_kor_tanilar.md` (göreli RMSE √(MSE oranı) ile 0,985;
   %1,5 ve %33 doğru); Tablo 7 = `sonuc_birincil.md` §2; heterojenlik ve sağlamlık sayıları = `sonuc_saglamlik.md`.
5. Girişteki sektör ölüm hızları: 2022 inşaat 23,3, diğer 7,1; 2024 27,7 ve 9,2 (H12).
6. Kayıt kırılmaları: 2016 farkı, 2018 5+ payı %13,2 vs %22,0–35,1, 2023 sigortalı 17.332.991 → 16.406.420 (−%5,3),
   Şubat 2023 fazla ölüm 87 (55–107) ve 20.03 kodlu 12 ölüm, `tur1_resmi_istatistik.md:34–35`'te kaynaklı.
7. Sapma kaydı 9 madde = makaledeki "dokuz değişiklik"; birincil kestiricileri değiştiren sapma yok.
8. Plan dondurma sırası: plan push 22:33:31 < sonuç push 23:19:52 (H15).

### 4.3 Atıflar

- **Crossref ile doğrulandı (13/13):** Abadie (2021); Abadie, Diamond ve Hainmueller (2010); Arkhangelsky vd. (2021);
  Borusyak, Jaravel ve Spiess (2024); Breiman (2001); Conley ve Taber (2011); Delp, Podolsky ve Aguilar (2009); Hino
  (2010) (yazar, dergi, 3(2), 137–142, yıl doğru; Japonca özgün başlık Crossref'te boş, Latin harfli başlık
  **doğrulanamadı**); Itoh vd. (2013); Kalkan ve Gerdan (2025); Rambachan ve Roth (2023); Santos Silva ve Tenreyro
  (2006); Toyosawa, Itoh ve Kikkawa (2011).
- **DOI'si yok, bu turda çevrimiçi doğrulanmadı:** Holm (1979) SJS 6(2) 65–70; Pedregosa vd. (2011) JMLR 12, 2825–2830.
  İkisi de bilinen yayınlarla tutarlı; DURUM.md önceki oturumda Crossref/JMLR'den doğrulandığını yazıyor (bu turda
  görülmedi).
- **Doğrulanamadı:** Eurostat (2013) ESAW özet metodolojisi (URL/katalog numarası yok; eklenmeli); Resmî Gazete
  (8 Şubat 2023, sayı 32098, CK 6785) sayı numarası; SBB (2026) raporu (URL yok); SGK (2017–2026) ve SGK (2024) künyeleri
  genel ana sayfaya gidiyor (doğrudan tablo bağlantısı önerilir).
- **İçerik doğruluğu:** 6331 atfı yanlış (E-07); ESAW cümlesi yanlış (E-08). Alan yazını paragrafındaki diğer
  özetlerin metin karşılığını bu turda okumadım (DURUM.md'ye göre önceki oturumda okundu).

## 5. Güçlü yanlar

1. **Dürüst sonuç ve yorum yasakları.** "Belirsiz" sonucu A'nın p = 0,040'ını öne çıkarmadan, B'nin negatif işaretini
   "azalma" diye satmadan raporlanmış. Sayım hedefindeki büyük A tahminleri (+0,17) ayrıca etiketlenmiş.
2. **Beyan.** Birincil sonucun tur 1 tahminleri görüldükten sonra seçildiği hem planda (§0) hem makale yöntem
   bölümünde açıkça yazılmış. Bu, alanda nadir görülen bir açıklık.
3. **Ana plan gerçekten sonuçtan önce dondurulmuş:** SHA'lar tutuyor, plan uzak depoya sonuçlardan 46 dakika önce
   gönderilmiş, tahmin betiğinde dondurma koruması var.
4. **Hesap doğruluğu:** birincil A/B, bağımsız bir GLM uygulamasıyla 1e-5 düzeyinde yeniden üretildi; tablolar
   raporlarla uyumlu.
5. **Veri hattı:** başlık metniyle tablo bulma, toplam bütünlüğü, mutasyon testleri, ham hücre karşılaştırmaları
   (11.375 hücre 0 fark), kayıt kırılmalarının belgelenmesi.
6. **Küçük küme sayısına uygun çıkarım:** randomizasyon çıkarımı, kapalı biçimli aralık, koşullu RI ve plasebo
   önbellek manifesti.
7. **ML analizinin olumsuz sonucu açıkça yazılmış:** öğrenici duyarlılığı ve zamanda plasebo makalede var.
8. **Atıflar:** DOI'li 13 kaynağın 13'ü künyesiyle doğru.

## 6. Genel hüküm

**Büyük düzeltme gerekli (major revision)**. Düzeltmelerin ana sonucu ("durum 4, belirsiz") değiştirmesi beklenmez.

Gerekçe:
- **P0 yok.** Birincil sayılar doğru, karar kuralı plana uygun uygulanmış, "belirsiz" sonucu payda zamanlaması (E-02),
  ön dönem kirlenmesi (E-13) ve kod yeniden hesabı (H4) karşısında ayakta kalıyor.
- Ancak dokuz P1'in dördü **yeni analiz ya da yeniden çerçeveleme** gerektiriyor; bu yüzden "küçük düzeltme" değil:
  - payda stok–akış duyarlılığı (E-02, B'nin büyüklüğünün ≈ üçte ikisi bu varsayıma bağlı);
  - güç/MDE cümlesinin eğilim altında yeniden yazılması (E-03);
  - özde ve tartışmada ön-kayıt söyleminin düzeltilmesi (E-04);
  - bileşim kanalının mekanik olarak sıfıra yakın olduğunun beyanı (E-05).
- Kalan P1'ler (E-01 test/manifest, E-06 kayıt dışılık, E-07 6331, E-08 ESAW, E-09 "bağımsız" ifadesi) birkaç saatlik
  metin ve tek satır kod düzeltmesidir, ama hakemin ilk okumada yakalayacağı türdendir. Özellikle E-07 bir İSG
  dergisinde hukuki bir hata, E-01 ise makalenin "yeniden üretilebilir panel" katkısını doğrudan çürütüyor.
- P2'lerin hiçbiri tek başına yayını engellemez; E-10, E-12 ve E-15 metin tutarlılığı için önerilir.
