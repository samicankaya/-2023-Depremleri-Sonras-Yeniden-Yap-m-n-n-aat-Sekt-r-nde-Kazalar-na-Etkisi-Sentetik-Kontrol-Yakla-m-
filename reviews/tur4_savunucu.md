# Denetim tur 4 — SAVUNUCU raporu (eleştirmen raporuna yanıt)

- **Tarih:** 2026-12-23
- **Rol:** Savunucu (yazar adına hakem yanıtı; nedensel çıkarım / resmî istatistik). Yanıtlanan rapor:
  `reviews/tur4_elestirmen.md` (E-01…E-20). Karar hakemindir; her yanıt dosya:satır, makale sayfası, sayı ya da
  komut çıktısıyla verilmiştir.
- **Denetlenen:** `C:\Users\samic\deprem-isg` (commit `7dbb99d`; çalışma ağacında yalnız `reviews/tur4_elestirmen.md`
  izlenmiyor), teslim nüshası `Downloads\KSU-JES-deprem-isg-makale.pdf` (12 s.) ve `makale/build.py`.
- **Kural:** Hiçbir proje dosyası değiştirilmedi. Bağımsız hesap betikleri proje dışında:
  `C:\Users\samic\AppData\Local\Temp\claude\s\573917913011\scratchpad\tur4\` (`s1_imput.py` → `s1_out.txt`,
  `s2_guc.py` → `s2_out.txt`, `pytest_out.txt`, `makale.txt` = PDF metni, `mevzuat\6331.pdf`).
- **Savunma ilkesi:** Haklı bulgu inkâr edilmedi. Hüküm ölçeği: **REDDEDİLİR** (eleştiri yanlış), **KISMEN** (doğru
  ama abartılı / zaten kısmen ele alınmış), **KABUL** (haklı).

## 0. Bağımsız yeniden hesaplar (savunucu)

| # | Ne | Sonuç |
|---|---|---|
| S1 | `pytest -p no:cacheprovider -q` (proje `.venv`) | 130 toplandı, **129 geçti, 1 kaldı** (`test_saglamlik.py:103 test_manifesto_uyumlu`). Eleştirmen doğru. |
| S2 | `scripts/make_manifest.py --check` | `1 fark: ('external/geo/KAYNAK.md', 'a25681c0…')`, çıkış 1. **Manifestteki 66 veri/belge dosyasının hepsi tutuyor**; tek fark 2026-12-22 12:52'de (`72c7ef5`) eklenen 8 satırlık bir belge dosyası. GeoJSON verisi (`tr-cities-utf8.json`, `5034488a…`) manifestte ve tutuyor. |
| S3 | A ve B, statsmodels GLM ile sıfırdan (il + yıl FE, offset log sigortalı, yalnız tedavisiz gözlemler) | A 2023/24/25 −0,0511 / +0,04336 / +0,09363, **θ_T +0,0685**; B −0,09367 / −0,05298 / −0,05649, **θ_T −0,05473**, eğilim 0,05378. `reports/sonuc_birincil.md` ile aynı. |
| S4 | E-02 payda: √(S_{t−1}·S_t) ve (S_{t−1}+S_t)/2 | Geometrik: **A +0,0985, B −0,0185** (eğilim 0,0499); aritmetik: A +0,0970, B −0,0204. Eleştirmenin sayıları **doğru**. A−B farkı 0,123 → 0,117; işaretler yine ayrışık (durum 4). |
| S5 | E-08: `kaza_g4 + kaza_g5p` (ESAW ≥ 4 gün) | A **+0,0632**, B **−0,0695** (eğilim 0,0565) → durum 4 değişmez. Ulusal g4/g5p oranı 2016 %4,5 → 2025 %9,2. |
| S6 | E-05: sektör hızları ve Deprem-11 bileşim endeksi (sabit 2022 ulusal λ) | 2022 ciddi kaza /100 bin: diğer **401**, imalat 1.915, inşaat **991**, ulaştırma 798, madencilik 5.215, ekonomi 942. Deprem-11 pay değişimi (2022 → 2024–25 ort.): inşaat +8,58, diğer −4,80, **imalat −3,44**, ulaştırma −0,38 puan. Endeks D11 955,4 → 962,6 / 946,0 (log ort. **−0,001**); Donör-60 936,8 → 908,1 / 889,9 (log ort. **−0,041**). |
| S7 | E-03: plasebo eğilimleri, kendi numpy IRLS'imle (10.000 çekiliş) | D11 eğilimi 0,05364, yüzdelik %99,94, z 3,01. Sapma #5 regresyonu: A = +0,0002 + 0,8195·e (artık SD 0,0287); B = −0,0014 − 1,5014·e (artık SD 0,0326); artıklar arası corr 0,763. Eleştirmenin H9'u **doğru**. |
| S8 | E-03: karar kuralının dört eğilim-kalıcılığı modelinde işletim özellikleri (plasebo artık çiftleriyle, korelasyon korunarak) | Durum 1 için %80 güç: **M1** değiştirilebilirlik 0,112; **M2** donör kalıcılığı (eleştirmen) **0,175**; **M3** eğilim tam sürer 0,101; **M4** eğilim 2022'de durur **0,235**. τ = 0'da P(durum 4): 0,40 / **0,93** / 0,45 / 0,50. Ayrıntı E-03. |
| S9 | E-11: sapma #5 artıklarının tersine çevrilmesiyle eğilime koşullu keşifsel aralık | A: τ̂ +0,024, %95 [−0,030; +0,078], p ≈ 0,43; B: τ̂ +0,027, [−0,039; +0,086], p ≈ 0,41 (tur3a S3-03 ile aynı p). |
| S10 | E-12: `sonuc_birincil.json` → `birincil.C.omega` | 60 ağırlığın **8'i tam 0** (eleştirmen "10" diyor), en küçük pozitif 0,0007, en büyük 0,0411, etkin N 38,97. ≤ 0,002 eşiğiyle sayılırsa 11. |
| S11 | E-20: Komşu-10 Σ/Σ | Sonra hız 855,548 (makale 855,6), 2023 inşaat payı 16,649 (makale 16,7). Eleştirmen doğru. |
| S12 | E-07: 6331 sayılı Kanun, mevzuat.gov.tr `1.5.6331.pdf` (metin çıkarıldı) | md. 2(2): "Ancak aşağıda belirtilen faaliyetler ve kişiler hakkında bu Kanun hükümleri uygulanmaz: … b) Afet ve acil durum birimlerinin müdahale faaliyetleri." RG 30/6/2012, sayı 28339. **Doğrulandı**; eleştirmen doğru. |
| S13 | E-16: git etiketleri, dosya zamanları, `scripts/ml_karsi_olgusal.py:148–152` | Ek planın SHA koruması kodda var (`RET: ML ek planı SHA uyuşmuyor`); `plan-v1-ek-ml` etiketi 01:27:08; ML plasebo dağılımları (yalnız donör, kör) 00:39–01:26 arasında üretilmiş. |
| S14 | Makale sayfa görüntüsü (s. 8) ve PDF yazı tipleri | Şekil 2 sans-serif (eleştirmen doğru); metin Times New Roman, Eşitlik 3 Cambria Math italik ("𝐸𝑡𝑘𝑖"). |

## 1. Hüküm özeti

| ID | Eleştirmen | Hüküm | Önerilen şiddet | Teslim öncesi zorunlu mu |
|---|---|---|---|---|
| E-01 | P1 | **KISMEN** | P2 | Evet (1 komut + 1 hücre) |
| E-02 | P1 | **KABUL** | P2 | Hayır (önerilir: 1 keşifsel satır + 1 cümle) |
| E-03 | P1 | **KISMEN** | P2 | Evet (güç cümlesi) |
| E-04 | P1 | **KISMEN** | P2 | Evet (Öz/Abstract'ta 2–4 sözcük) |
| E-05 | P1 | **KISMEN** | P2 | Evet (Giriş'te bir sözcük, Tartışma'da bir cümle) |
| E-06 | P1 | **KABUL** | P2 | Evet (1 cümle) |
| E-07 | P1 | **KABUL** | **P1** | Evet (1 cümle + künye) |
| E-08 | P1 | **KABUL** | P2 | Evet (1 cümle) |
| E-09 | P1 | **KISMEN** | P2 | Önerilir |
| E-10 | P2 | **KISMEN** | P2 | Önerilir |
| E-11 | P2 | **KISMEN** | P2 | Önerilir |
| E-12 | P2 | **KABUL** (sayı düzeltmesiyle) | P2 | Evet (1 yan cümle) |
| E-13 | P2 | **KISMEN** | P2 | Önerilir |
| E-14 | P2 | **KABUL** | P2 | Önerilir |
| E-15 | P2 | **KISMEN** | P2 (düşük) | Önerilir |
| E-16 | P2 | **REDDEDİLİR** | yok | Hayır |
| E-17 | P2 | **KISMEN** | P2 | Hayır (depo işi) |
| E-18 | P2 | **KABUL** | P2 | Önerilir (depo işi) |
| E-19 | P2 | **KISMEN** | P2 | Hayır |
| E-20 | P2 | **KABUL** | P2 | Evet (yuvarlama, Tablo 6 notu) |

**Sayım:** REDDEDİLİR 1, KISMEN 11, KABUL 8. Önerilen şiddet: **P0 0, P1 1 (E-07), P2 18, yok 1.**

---

## 2. Bulgu bulgu yanıt

### E-01 — Test paketi / manifest (eleştirmen P1) → **KISMEN, P2 (teslim öncesi zorunlu)**

**Doğru olan.** S1–S2 eleştirmenin olgusunu birebir doğruluyor: 129/130, manifest 1 fark. Makale Tablo 2 (s. 4,
`build.py:379`) "130 / 130 geçti" diyor; `DURUM.md` bu sayıyı 12:45 girdisinde yazmış, kırılma 12:52'de (`72c7ef5`)
oluşmuş, PDF 15:43'te üretilmiş. Yani teslim nüshasındaki sayı **eskimiş ve yanlış**. `git ls-files` `KAYNAK.md`'nin
depoda olduğunu gösteriyor; temiz klonda `build_panel.py:54–59` gerçekten "çıktı yazılmadı" ile durur.

**Abartılı olan.** "Veri hattı şu anda kırık" ifadesi okura veri bütünlüğü bozulmuş izlenimi veriyor. Oysa farkın
tamamı, manifestten sonra eklenen 8 satırlık bir **belge** dosyası; ham verinin 66 kaydının hepsi tutuyor ve panel SHA'sı
(`d6325c2c…`) değişmedi. Koruma tasarlandığı gibi çalışmış (makale s. 3: "tek bir dosya bile farklıysa çıktı
üretmez"). Bu, bir veri hatası değil, bir **güncelleme adımının unutulması**dır; düzeltme tek komuttur.

**En küçük yeterli düzeltme.** `.venv/Scripts/python scripts/make_manifest.py --write` → `pytest` (130/130 beklenir) →
commit; Tablo 2 hücresini komut çıktısından doldur. (Alternatif: `KAYNAK.md`'leri manifest dışına almak; ancak diğer
üç `KAYNAK.md` manifestte olduğundan tutarlılık için `--write` daha doğru.)

### E-02 — Payda stok, pay akım (P1) → **KABUL, P2**

**Doğru olan.** S4 sayıları birebir üretti: geometrik ortalama maruziyetle A +0,0985, B −0,0185. Sigortalı sayısının
referans ayı kaynakta doğrulanamamış (`tur2_veri_hatti.md:74` V2-19; `:88` A-08) ve makalede yok. Sonuç döneminde
Deprem-11 sigortalısı 2024'te donörlerden +0,073 log hızlı büyümüş (S4 tablosu). Eleştiri yerinde ve plan §13'te
yalnız 2023 (EYT) için konmuş.

**Şiddet neden P2.** (i) Kaydırma A ve B'de **aynı yönde ve neredeyse aynı büyüklükte** (+0,030 / +0,036); A−B farkı
0,123 → 0,117. Karar kuralı işaretlere dayandığından durum 4 değişmez (eleştirmen de kabul ediyor). (ii) Makale B'nin
büyüklüğünü zaten yorumlamıyor: "B'nin negatif işareti de 'azalma' diye okunamaz" (s. 8). (iii) Geometrik ortalama
"doğru" payda değil, bir alternatif varsayımdır: Tablo 1.10 yıllık ortalama ise kaydırma gereksizdir. Yön belirsizliği
olan bir ölçüm varsayımı, bir sınırlılık cümlesi ve bir keşifsel satırla karşılanır; tasarım değişikliği gerektirmez.

**Düzeltme.** Yöntem, "Kayıt Kırılmaları ve Payda Seçimi"nin sonuna: "Sigortalı sayısının referans ayı (yıl sonu ya da
yıllık ortalama) yayımlanmış metaveriden doğrulanamamıştır. Yıl sonu stoku varsayılıp ardışık yıl sonlarının geometrik
ortalaması maruziyet alındığında A +0,099, B −0,019 olmakta, karar durumu değişmemektedir (keşifsel)." Sapma kaydına
#10 olarak "keşifsel, sonuç görüldükten sonra". Sınırlılıklar paragrafına "il × ay sigortalı" ihtiyacı.

### E-03 — Karar kuralının eğilim altında işletim özellikleri (P1) → **KISMEN, P2 (güç cümlesi zorunlu)**

**Doğru olan.** S7–S8 eleştirmenin M2 sayılarını birebir üretti: τ = 0'da P(durum 4) 0,929; τ = 0,114'te
P(B anlamlı +) 0,178; durum 1 için %80 güç τ ≈ 0,175 (+%19). Plan §6'nın uyarısı (`on_analiz_plani_v1.md:170–171`)
makaleye taşınmamış. Güç cümlesinin ima ettiği "%12'nin üstü yakalanır" yalnız değiştirilebilirlik altında doğru.

**Abartılı olan.**
1. **Tek bir modeli "gerçek eğilim yapısı" diye sunuyor.** M2, Deprem-11 eğiliminin donörlerin *gürültü* eğilimleri
   kadar (≈ ⅓) kalıcı olduğunu varsayar. Bu hesabı ilk yapan denetçi bunu açıkça uyarmıştı: "Deprem-11'in eğilimi
   plasebo dağılımında z ≈ 3,0'dır; büyük ölçüde gürültü değil yapısal olabilir … '⅓ kalıcılık' Deprem-11 için bir
   **alt sınır** gibi okunmalı; hesap kanıt değil yorum aracıdır" (`tur3a_sonuc_denetimi.md:83`). S8'de aynı gürültü
   yapısıyla diğer modeller:

   | Model | τ = 0'da P(durum 4) | Durum 1 için %80 güç τ (log) | Yüzde |
   |---|---|---|---|
   | M1 değiştirilebilirlik (plan §6) | 0,40 | 0,112 | %11,9 |
   | M3 eğilim tam doğrusal sürer (B doğru) | 0,45 | **0,101** | %10,6 |
   | M2 donör kadar kalıcı (eleştirmen) | **0,93** | 0,175 | %19,1 |
   | M4 eğilim 2022'de durur (A doğru) | 0,50 | **0,235** | %26,5 |

   Doğru ifade "eğilim kalıcılığına bağlı olarak MDE ≈ %11–27" olur; "%19" tek bir ara senaryodur.
2. **Makaledeki cümle sözcük anlamıyla yanlış değil.** "%12,1'in altındaki bir artışı %80 olasılıkla saptayamaz"
   (s. 6, `build.py:509`) dört modelin hepsinde doğrudur (MDE ≥ 0,101 her modelde). Eksik olan, üst tarafın modele bağlı
   olduğunun söylenmemesi.
3. **Makale M2 bilgisini zaten veriyor.** s. 8: "Karşılaştırma illerinde ön dönem eğilimi 2024–2025'e tam doğrusal
   taşınmamaktadır (… regresyon katsayısı 2024 için 0,30, 2025 için 0,05 …), ancak kısmi kalıcılık da
   reddedilememektedir … etkisiz bir grupta A'nın beklenen değeri +0,044, B'ninki −0,082". Okur M2'nin iki sonucunu
   (A yukarı, B aşağı yanlı) makaleden alabiliyor.
4. **"Belirsiz sonucu tasarımın neredeyse kaçınılmaz çıktısı" okuması tek yanlı.** Sıfır etkide durum 4 vermek kuralın
   *istenen* davranışıdır (yanlış pozitifi engeller: M2'de τ = 0'da P(durum 1) = 0,000). Ayrıca durum 4 bilgi taşır:
   M2'de P(durum 4 | τ = 0,15) = 0,006, M3'te P(durum 4 | τ = 0,082) = 0,033. Yani gözlenen durum 4, M1–M3 altında
   ≈ %15'in üstündeki artışlarla bağdaşmaz; yalnız M4 altında ≈ %25'e kadar artışlar dışlanamaz. Bu, makaleye
   eklenebilecek olumlu bir bilgidir.

**Düzeltme (s. 6 ve s. 10'daki iki güç cümlesi).** "Güç analizine göre karar kuralı, değiştirilebilirlik altında
ciddi kazadaki %12,1'in (0,114 log) altındaki bir artışı %80 olasılıkla saptayamaz. Bu eşik Deprem-11'in ön dönem
eğiliminin ne ölçüde sürdüğüne bağlıdır: eğilim tam sürerse ≈ %11, karşılaştırma illerindeki kadar sönerse ≈ %19,
hiç sürmezse ≈ %27'dir (keşifsel)." Sapma kaydına keşifsel olarak.

### E-04 — "Tahminden önce dondurulmuş" söylemi (P1) → **KISMEN, P2 (Öz zorunlu)**

**Doğru olan.** Öz (`build.py:229`, s. 1) "etki tahmininden önce", Abstract (`:244`) "frozen before estimation"
diyor; tur 1'de iki basit etki tahmini görülmüştü (plan §0). Plan §0'ın doğru ifadesi "bu plandaki kestiricilerle ilk
etki tahmininden önce"dir. Öz bu nitelemeyi düşürmüş.

**Zaten ele alınmış olan.** Beyan makalede iki yerde, açık ve sayılarıyla var: Yöntem "Analiz Planı ve Beyan" (s. 4:
"bir ön kayıt değil … ilk veri denetimi sırasında … eğilimsiz +0,183, … −0,052 görmüş ve birincil sonuç değişkenini
bunları gördükten sonra seçmiştir … işaretlerinin ayrışması … önceden büyük olasılıkla bilinmekteydi") ve Sınırlılıklar
(s. 10: "Birincil sonuç değişkeni ilk denetimde iki basit tahmin görüldükten sonra seçilmiştir"). Eleştirmenin kendisi
bunu güçlü yan sayıyor (§5.2).

**Yanlış okunan.** Tartışma cümlesi (`build.py:704`) "bu seçeneği" — yani "araştırmacının tercihine göre birbirine zıt
iki sonuçtan birinin sunulması"nı — ortadan kaldırdığını söylüyor. Bu doğrudur: kural tek kestirici seçimini ve
birleştirmeyi yasaklıyor (plan §4.2). Sonucun öngörülebilir olması bu iddiayı çürütmez; işaretleri bilen bir
araştırmacı A'yı ya da B'yi kayıran bir kural yazabilirdi, yazmamıştır. Eleştirmenin "%93 olasılıkla durum 4" dayanağı
yalnız M2'ye bağlıdır (E-03).

**Düzeltme.** Öz: "…yorum kuralı, bu kestiricilerle ilk tahminden önce dondurulmuş bir analiz planında
belirlenmiştir" (+2 sözcük). Abstract: "frozen before estimation" → "frozen before estimation with these estimators"
(+3 sözcük; 200 sınırı için başka bir yerden 3 sözcük düşülmeli, ör. "Social Security Institution yearbooks were
combined" → "SSI yearbooks were combined"). Birincil sonucun seçim zamanını Öz'e eklemek isteğe bağlıdır; Yöntem ve
Sınırlılıklar'daki beyan yeterlidir. Tartışma cümlesine isteğe bağlı yan cümle: "…, ancak iki kestiricinin
işaretlerinin ayrışacağı plan yazılırken büyük olasılıkla biliniyordu."

### E-05 — İnşaatın ciddi kaza hızı ve bileşim kanalı (P1) → **KISMEN, P2**

**Doğru olan.** (i) Giriş'teki "İnşaat, iş kazalarının hem **en sık** … sektörlerden biridir" (`build.py:278`) ciddi
kaza için projenin verisiyle desteklenmiyor: 2022'de inşaat 991, ekonomi geneli 942 /100 bin (S6); dayanak yalnız
ölüm. (ii) Tartışma (`build.py:720`) bileşim ölçüsünün küçüklüğünü yalnız "ulusal hızlar Deprem-11'i içerir"e
bağlıyor; asıl açıklama yazılmamış.

**Yanlış olan.** "θ_T − θ_W tanım gereği küçük / bileşim katkısı sıfıra yakın çıkmak zorunda" çıkarımı hatalı.
Bileşim etkisi inşaatın "inşaat dışı ortalama"ya oranıyla değil, **payını kaybeden sektörlerin** hızıyla belirlenir.
Ekonominin en büyük grubu "diğer"in hızı 401'dir; inşaat bunun **2,5 katı**. Deprem-11'de inşaatın +8,6 puanlık
kazancının yalnız diğer'den gelseydi bileşim katkısı ≈ log(1 + 0,086·(991 − 401)/955) ≈ **+0,05** olurdu. Katkının
küçük çıkmasının nedeni ampiriktir: kaybın 3,4 puanı yüksek riskli **imalattan** (1.915) gelmiştir ve endeks düz
kalmıştır (S6: −0,001). Ayrıca kıyas donörlere göredir: Donör-60'ın endeksi aynı dönemde −0,041 düşmüştür (imalat
payı 27,1 → 24,5); Deprem-11'in bileşimi donörlere göre **daha riskli** hâle gelmiştir ve raporlanan θ_T − θ_W = A
+0,023 bununla uyumludur. Yani makaledeki "küçüktür" bir bulgudur, tanımın mekanik sonucu değildir.

"İnşaatta ölümcül olmayan kazaların eksik bildirilmesi" ise eleştirmenin de dediği gibi kanıt değil olasılıktır; bir
sınırlılık cümlesi olarak eklenebilir.

**Düzeltme.** Giriş: "İnşaat, iş kazalarının en ağır sonuçlandığı sektörlerden biridir" ("en sık" çıkar). Tartışma,
`build.py:720` sonrası: "Bunun başlıca nedeni, ulusal ciddi kaza hızının inşaatta (2022'de 100.000'de 991) ekonomi
ortalamasına (942) yakın olması ve deprem bölgesinde inşaatın payını hem düşük riskli hizmetlerden hem de yüksek
riskli imalattan almasıdır." İsteğe bağlı sınırlılık: inşaatta ölümcül olmayan kazaların eksik bildirilme olasılığı.

### E-06 — Kayıt dışı ve geçici koruma altındaki işgücü (P1) → **KABUL, P2**

**Doğru olan.** `makale/build.py`'de "kayıt dışı", "geçici koruma", "Suriye" geçmiyor; tur 1 bunu işaretlemiş
(`tur1_nedensel.md:65, 175`) ve projenin kendi planı da "raporda tartışılacak" demiş (`docs/proje_plani.md:91, 100`).
Bu bir söz verilip tutulmamış maddedir.

**Şiddet neden P2.** Makale kapsamı zaten açık yazıyor: pay ve payda "5510 sayılı Kanun'un 4-1/a maddesi kapsamındaki
sigortalılara ait tablolardan" (s. 3), sonuç cümleleri "kayıtlı istihdam" diyor (Öz, s. 10–11). Eksik, tahmin hedefinin
adı ve bir sınırlılık cümlesidir; yeni analiz gerekmez.

**Düzeltme.** Tahmin Hedefleri'nin ilk cümlesine "…4/1-a kapsamındaki kayıtlı çalışanlar arasında SGK'ya bildirilen
ciddi iş kazası…". Sınırlılıklara: "Kayıt dışı çalışanlar ve geçici koruma altındaki işgücü paydada yer almaz; kazaları
bildirilmiyorsa etki sıfıra doğru, kaza sonrası kayda alınıyorsa yukarı yanlı olabilir; yön belirsizdir."

### E-07 — 6331 sayılı Kanun md. 2/2-b (P1) → **KABUL, P1**

S12 metni birincil kaynaktan doğruladı: istisna yalnız "afet ve acil durum **birimlerinin müdahale faaliyetleri**"dir.
Makale (s. 2, `build.py:298`) "afet ve acil durumlarda Kanun hükümlerinin uygulanmayacağını" diyor; bu, yeniden yapım
işlerinin de istisnada olduğu yanlış izlenimini verir. Cümle bağlamı arama-kurtarma olsa da ifade genel ve yanlıştır;
bir İSG dergisinde hakemin ilk yakalayacağı türden hukuki hata. Şiddet korunmalı, düzeltme maliyeti çok küçük.

**Düzeltme.** "…6331 sayılı Kanun'un 2/2-b maddesine göre Kanun, afet ve acil durum birimlerinin müdahale
faaliyetlerine uygulanmaz; yeniden yapım işleri bu istisnaya girmez." Kaynakçaya: "6331 sayılı İş Sağlığı ve Güvenliği
Kanunu. (2012, 30 Haziran). Resmî Gazete, 28339." (md. 2(1)'in çırak ve stajyerleri kapsama aldığı da aynı metinde.)

### E-08 — ESAW tanımı (P1) → **KABUL, P2**

**Doğru olan.** `tur2_veri_hatti.md:73` (V2-18): SGK Metaveri İK Tablo 2'ye göre ESAW'a "4" ve "5 veya daha fazla"
birlikte giriyor; A-06 (`:86`) "dondurmadan önce" düzeltilmesini istemiş, `veri_sozlugu.md:41` hâlâ eski metin. Makale
s. 4 (`build.py:420`) "en yakın tanım budur" diyor. Tek bir sütun olarak en yakın olan g5p'dir, ama g4 + g5p tam
karşılıktır; cümle bu yüzden yanıltıcı.

**Şiddet neden P2.** V2-18'in kendisi "büyük olasılıkla" ve "SGK'nın sütunları bu kurala göre saydığı açıkça yazmıyor"
diyor (hüküm KISMEN). Sayısal etki küçük ve sonuç sağlam: S5'te g4 + g5p ile A +0,063, B −0,070, durum 4. Birincil
sonucun seçimi kullanıcı kararıdır; değişen yalnız gerekçe cümlesi.

**Düzeltme.** "ESAW'ın 'üç günden uzun iş göremezlik' tanımı SGK metaverisine göre '4 gün' ve '5 gün ve üzeri'
sütunlarının toplamına karşılık gelir; birincil sonuç bundan yaklaşık %5–9 daha dar olan 5+ sütunudur. İki sütunun
toplamıyla sonuç değişmemektedir (A +0,063, B −0,070; keşifsel)." Sözlükte A-06.

### E-09 — "Bağımsız denetim" ifadesi (P1) → **KISMEN, P2**

**Doğru olan.** "Bağımsız" okura insan ekibi çağrıştırır; YZ niteliği yalnız s. 11'deki beyanda, parantez içinde.

**Abartılı olan.** (i) Beyan makalede var ve açık: "ayrı yapay zeka oturumlarında yapılan bağımsız yeniden
hesaplamalar" (s. 11, TR ve EN). (ii) "aynı bulunmuştur" sayısal yeniden hesap için **doğrudur** (eleştirmen de kabul
ediyor; tur3a §1.1'de fark < 10⁻¹³, bu turda S3 ve eleştirmenin H4'ü). S3b-01 (eksik θ_W kolu) ve S3c-01 (yorum)
sayısal uyuşmazlık değil, eksik raporlama ve yorum düzeltmesidir; sapma #8 ve #9'da açıkça kayıtlıdır ve makale "dokuz
değişiklik … sapma kaydında" diyor (s. 4). Hata saklanmamıştır.

**Düzeltme.** Eleştirmenin önerisi uygundur: "…analizden ayrı YZ oturumlarında yürütülen üç denetim turunda yeniden
hesaplanmış, sayısal fark bulunmamış; eksik raporlama kalemleri tamamlanmıştır (sapma kaydı #4, #8, #9)." Tablo 2'de
"Bağımsız denetim" → "Ayrı oturumda (YZ) denetim".

### E-10 — Sağlamlık sayısı ve aralığı (P2) → **KISMEN, P2**

**Doğru olan.** (i) `+0,016` alt ucu ve `p = 0,62` üst ucu θ_W'nin 2025 hariç satırından (`sonuc_saglamlik.md:22`);
θ_T için A'nın en küçüğü +0,033 (Gaziantep LOO). (ii) OHAL-10 ile LOO-Elazığ aynı analiz (S3b-11, açık). (iii)
`bulgular_ozeti.md:130` "30'u aşkın", makale "80'i aşkın".

**Abartılı olan.** (i) θ_W satırları planın kendi sağlamlık listesindedir (§10.4 ve §10.9); "önceden belirlenmiş
sağlamlık sürümlerinin tamamı" demek planla tutarlıdır, eksik olan yalnız hedeflerin ayrı verilmesi. (ii) Sayı
şişirme değil, sınırdadır: `sonuc_saglamlik.md` §2'de 20 iki-kestiricili satır + 60 donör LOO = 80 analiz, hepsi durum
4; OHAL-10 = LOO-Elazığ tekrarı düşülünce 79; eşit ağırlıklı sürümde de işaretler ayrışık (Aort +0,078, Bort −0,045),
yani 80 farklı analizde aynı örüntü. "80'i aşkın" en fazla bir birim abartılıdır. (iii) A0 (+0,181) parantez listesinde
yok ve hemen sonraki cümlede ayrıca veriliyor (s. 10); "A pozitif" önermesi A0 için de doğru.

**Düzeltme.** s. 9: "…11 tedavi ilinin ve 60 karşılaştırma ilinin tek tek çıkarılması ile tasarım değişikliklerinin
tamamında A pozitif (θ_T için +0,033 ile +0,098), B negatif (−0,069 ile −0,003) … (sektör içi risk θ_W'nin sağlamlık
sürümleri de durum 4'tedir)." s. 11: "Bulgular 79 sağlamlık sürümünde aynıdır" ya da "önceden belirlenmiş bütün
sağlamlık sürümlerinde". Özet raporu aynı sayıya getirin.

### E-11 — Koşullu RI ve eğilime koşullu değerlerin belirsizliği (P2) → **KISMEN, P2**

**Abartılı olan.** Koşullu RI'nin ne olduğu makalede doğru tanımlı: s. 6 "ön dönem **kaza toplamı** Deprem-11'e benzeyen
çekilişlerle sınırlı bir koşullu test" ve s. 8 "ön dönem kaza toplamı Deprem-11'e benzeyen 2.963 çekilişle". Okur
koşullamanın büyüklüğe olduğunu bilir. "Bu nedenle" bağlacı A'nın p'sinin "etki var" okunamamasını eğilim yüzdeliğine
bağlar; bu çıkarım doğrudur (RI değiştirilebilirlik varsayar, plan §5). İki nokta üst üste sonrası ek bir duyarlılık
sayısıdır, kanıtın kendisi değil.

**Doğru olan.** Sapma #5 değerlerine belirsizlik eklenmemiş; "+0,025, iki kestiricide aynı yönde" bir etki tahmini
gibi okunabilir. S9 sayıları hazırdır.

**Düzeltme.** s. 8: "…koşullu testte" → "…ön dönem büyüklüğüne koşullu testte". 0,025 cümlesine: "(keşifsel; artıklara
göre A için %95 [−0,030; +0,078], B için [−0,039; +0,086], p ≈ 0,4; etkisiz bir grupla ayırt edilemez)".

### E-12 — SDID birim ağırlıkları (P2) → **KABUL (sayı düzeltmesiyle), P2**

"Neredeyse eşit" ifadesi (`build.py:623`) gerçek tahmin için fazla güçlü: ağırlıklar 0–0,041, eşit ağırlık 0,0167,
etkin N 39/60. İfade plan §4.3'teki donör plasebolarından taşınmış. **Ancak eleştirmenin "60 donörün 10'u 0" sayısı
yanlış:** S10'da tam sıfır 8'dir (en küçük pozitif 0,0007); "10" ancak ≤ 0,001–0,002 eşiğiyle elde edilir.

**Düzeltme.** "…birim ağırlıkları 60 ilin 52'sine yayılmıştır (etkin karşılaştırma ili sayısı 39; en büyük ağırlık
0,041)."

### E-13 — Ön dönem ve donör kirlenmeleri (P2) → **KISMEN, P2**

**Doğru olan.** "Sivrice" ve "COVID" makalede geçmiyor; beyan eksik.

**Zaten ele alınmış olan.** (i) Sivrice: Elazığ'ın çıkarıldığı sürüm önceden belirlenmiş ve raporlanmış (OHAL-10 =
LOO-Elazığ: A +0,066, B −0,066, durum 4; plan §10.2 Elazığ'ı "(2020 Sivrice)" diye adlandırıyor). (ii) COVID ve 2018–19
kur krizi ulusal şoklardır ve yıl sabit etkileri tarafından emilir; yalnız Deprem-11'e farklı etkileri sorun olur.
Eleştirmenin kendi H11'i eğilimin bu kirlenmelerden gelmediğini gösteriyor (0,054–0,058) ve "bu bulgu savunucunun
lehinedir" diyor. (iii) Zamanda plasebo 2021'e konarak 2020 (COVID + Sivrice) sahte tedaviden ayrılmıştı (plan §11.2;
`tur1_nedensel.md:136`).

**Düzeltme.** Sınırlılıklara bir cümle: "Ön dönem 2018–19 kur krizini, 2020–21 COVID-19 dönemini ve Elazığ'da 2020
Sivrice depremini içerir; Elazığ ya da 2020–21 dışarıda bırakıldığında ön dönem eğilimi 0,054–0,058 arasında
kalmaktadır (keşifsel). Karşılaştırma havuzunda İzmir (2020) ve Düzce (2022) depremleri yaşamıştır."

### E-14 — "Göç şoku en büyük 10 il" (P2) → **KABUL, P2**

Ad plan §10.5 ve sapma #1'den geliyor ve ölçü sonuç görülmeden sabitlendi; ölçü (net göç **hızındaki** değişim) bir
"şok" ölçüsü olarak savunulabilir. Ama S3b-06 ölçünün adıyla yazılmasını istemişti ve uygulanmamış; seçilen iller küçük,
net göç alan iller. Düzeltmenin maliyeti sıfır: "2023 net göç hızındaki değişimin en büyük olduğu 10 karşılaştırma
ili".

### E-15 — "Mutlak kaza yükü arttı" (P2) → **KISMEN, P2 (düşük)**

**Abartılı olan.** Makale nedensel atfı yapmıyor. Bulgular (s. 10): "ön dönem eğilimine göre düzeltildiğinde kaybolur
… bunun sigortalı başına riskteki bir artıştan kaynaklandığı gösterilememektedir". Tartışma: "2022 tabanlı
projeksiyonun üstüne çıkmıştır" (varsayım adıyla). "Mutlak kaza yükü bölgede artmıştır" betimsel olarak doğrudur:
Deprem-11'de ciddi kaza 2022'de 12.694, 2024'te 14.691, 2025'te 15.899 (panel). Denetim ve sağlık hizmeti planlaması
için ilgili olan da karşı-olgusal fark değil, mutlak yüktür; Sonuç'taki politika cümlesi bu yüzden atıf gerektirmez.

**Doğru olan.** "Yeniden yapım programlarında … mutlak kaza yükündeki artış" ifadesi, artışın yeniden yapımdan
kaynaklandığı biçiminde okunabilir.

**Düzeltme.** Tartışma `build.py:725`: "…mutlak kaza sayısı bölgede artmıştır (betimsel; bu artış yeniden yapıma
atfedilemez)." Sonuç'ta "mutlak kaza yükündeki artış" → "kayıtlı istihdamla birlikte artan mutlak kaza yükü".

### E-16 — ML ekinin dondurulması (P2) → **REDDEDİLİR (şiddet: yok)**

Makalenin iddiası (s. 4): ek plan "ML tahmini hesaplanmadan önce **aynı yolla** dondurulmuştur (plan-v1-ek-ml)". Ana
plan için makalenin tanımladığı "yol" SHA-256 özeti ve sürüm denetim etiketidir (s. 4: "SHA-256 özeti ve sürüm denetim
etiketiyle (plan-v1) dondurulmuştur"); uzak depoya push zamanı makalede iddia edilmiyor. Ek plan için üçü de var: SHA
dosyası, `plan-v1-ek-ml` etiketi (01:27:08) ve tahmin betiğinde SHA koruması (`scripts/ml_karsi_olgusal.py:148–152`).
Ek ayrıca sonuçlar görüldükten sonra yazıldığını kendisi beyan ediyor (ek §0; sapma #7; makale s. 4). İddia sözcük
anlamıyla doğrudur. Eleştirmenin gözlemi (ana plan için sunucu tarafında bağımsız bir zaman sırası var, ek için yok)
doğrudur ve **ana planın lehine** bir ek güçtür; makaleye "ana plan sonuçlardan 46 dakika önce uzak depoya
gönderilmiştir" diye eklenebilir. Ek için düzeltme gerekmez. "Ortalama öğrenicinin sonucu öngörülebilirdi" notu ek
planın kendi beyanıyla (§6.3) uyumludur ve makale bunu zaten söylüyor ("A'dan bağımsız bir kanıt değildir", s. 9).

### E-17 — Yeniden üretim kırılganlığı (P2) → **KISMEN, P2**

**Doğru olan.** 15 dondurulmuş `.npy` depoda yok (`.gitignore: data/interim/`); farklı platformda bit düzeyinde eşitlik
sınanmamış; makale sayıları elle yazılmış.

**Abartılı olan.** SHA kapısı bilinçli bir bütünlük tasarımıdır (plan §14; `tahmin.py:51–65`): dondurma garantisini tam
da bu verir. Eleştirmenin önerdiği "< 1e-10 tolerans" bu garantiyi zayıflatır. Doğru çözüm dağılımları arşivlemektir
(eleştirmenin ilk önerisi). Elle yazılan sayılar bu turda iki taraf tarafından bağımsız doğrulandı (eleştirmen H4–H7;
savunucu S3, S10, S11, Tablo 5 ve 7 ile `sonuc_birincil.md`); tek tutarsızlık örneği ("80/30") makale ile bir iç özet
arasındadır, makale ile JSON arasında değil. `makale/`'nin git dışı olması bir tercihtir (`DURUM.md`; yazar bilgisi
`yazar.json`).

**Düzeltme.** 15 `.npy`'yi (toplam ≈ 2 MB) Zenodo'ya ya da depoya koyun, SHA'ları aynen kalsın; README'ye "dağılımlar
yeniden üretilirse platforma bağlı son bit farkları SHA kapısını tetikleyebilir; arşivlenen dosyaları kullanın" notu.
JSON'dan tablo dolduran adım isteğe bağlıdır.

### E-18 — Eskimiş belgeler (P2) → **KABUL, P2**

Doğrulandı: `README.md` "Yöntem" hâlâ `docs/on_analiz_plani.md (taslak; ilk tahminden önce dondurulacak)` ve alt başlık
"Sentetik Fark-içinde-Farklar ve Poisson Olay Çalışması"; sözlükte A-06/A-08 tur 2'den beri açık (tur 2 bunları
"dondurmadan önce" istemişti; bu bir süreç kaçağıdır). Depo adındaki "Sentetik Kontrol" eskimiş; depo adını değiştirmek
kullanıcı kararıdır, README'ye bir not yeterlidir. Hiçbiri makale sonucunu etkilemez.

### E-19 — Lisans ayrıştırması (P2) → **KISMEN, P2**

`LICENSE-data` üçüncü taraf verisi için "bu kurumların kendi kullanım koşulları geçerlidir" diyor ve `komsu1`'in ODbL
kökenini adıyla yazıyor; yani kaynak ve lisans **beyan edilmiş**. `komsu1`'in ODbL anlamında "insubstantial" olup
olmadığı (10 ili işaretleyen ikili bir sütun) hukuki bir sorudur; bu turda **doğrulanamadı**. Önerilen tek cümlelik
istisna ("`komsu1` sütunu ODbL 1.0 kapsamındadır, CC BY 4.0 ona uygulanmaz") zararsız ve önerilir; SGK/TÜİK koşul
bağlantıları da eklenebilir. Makaleyi etkilemez.

### E-20 — Biçim/sunum (P2) → **KABUL, P2**

Doğrulandı: Komşu-10 855,548 → **855,5** (makale 855,6) ve 16,649 → **16,6** (makale 16,7) (S11); Eşitlik 3'te "Etki"
Cambria Math italik (S14); Şekil 2 sans-serif (s. 8 görüntüsü). Tablo 6 notu (s. 9) "Bu değerler … plan dondurulmadan
önce hesaplanmıştır" son sütun (θ_T, p) için yanlış; not "RMSE, göreli RMSE, MDE ve zamanda plasebo sütunları" diye
sınırlanmalı. Düzeltmeler mekaniktir.

---

## 3. Eleştirmenin hatalı hesap ve yanlış okumaları

1. **E-12 sayısı:** "60 donörün 10'u 0 ağırlıkta" → `omega`'da tam sıfır **8**; 10 ancak ≤ 0,001–0,002 eşiğiyle (S10).
2. **E-05 mekanizması:** "İnşaat/diğer oranı ≈ 1 → bileşim katkısı sıfıra yakın çıkmak zorunda / tanım gereği küçük"
   yanlış akıl yürütme. Belirleyici olan, payını kaybeden sektörlerin hızıdır; en büyük grup "diğer"in hızı inşaatın
   %40'ı. Katkı, kaybın bir kısmının imalattan gelmesi nedeniyle **ampirik olarak** küçük; donörlere göre bileşim
   Deprem-11 aleyhine kaymıştır (S6). "Bulgu değil" hükmü yanlış.
3. **E-03 genellemesi:** M2 sonucunu "bu panelin gerçek eğilim yapısı" diye sunması. Aynı gürültü yapısıyla MDE
   kalıcılık varsayımına göre 0,10–0,24 arasında; M2'nin varsayımı, hesabı ilk yapan denetçinin uyarısına göre bir alt
   sınırdır (`tur3a_sonuc_denetimi.md:83`). Makaledeki güç cümlesi sözcük anlamıyla dört modelde de doğrudur.
4. **E-04 Tartışma cümlesi:** "bu seçenek" tek kestirici seçme seçeneğidir; kural bunu gerçekten kaldırır. Eleştiri,
   cümleyi "sonucun önceden bilinmediği" iddiası gibi okumuş.
5. **E-16:** "aynı yolla" ifadesini uzak depo push zamanı iddiası gibi okumuş; makale yolu SHA + etiket olarak
   tanımlıyor ve ek için ikisi de var.
6. **E-01 sunuşu:** "veri hattı kırık" — ham verinin 66/66 kaydı tutuyor; fark yalnız bir belge dosyası.
7. **E-15:** makalenin sayım bulgusunu "eğilime göre düzeltildiğinde kaybolur" diye zaten nitelediğini ve Tartışma
   cümlesinin betimsel olduğunu göz ardı etmiş.
8. **E-10:** θ_W satırlarını "başka hedefi karıştırma" diye nitelemiş; plan §10.4 ve §10.9 bunları sağlamlık listesine
   kendisi koyuyor (yalnız ayrı verilmeleri gerekir).

Eleştirmenin doğru bulduğum sayıları: H1, H2, H4, H8 (E-02), H9–H10 (E-03, M2 altında), H11, H12 (sayılar; yorum
hariç), H14 (6331), Komşu-10 yuvarlamaları. Tümü S1–S14'te bağımsız olarak yeniden üretildi.

## 4. Eleştirmenin gözden kaçırdığı güçlü yanlar

1. **Sonuç çoklu ölçüm varsayımına sağlam.** Durum 4; payda zamanlaması (geometrik/aritmetik), ESAW tanımı (g4 + g5p),
   aktif sigortalı paydası, OHAL-10 ve 80 sağlamlık sürümünde değişmiyor. Bu turda eklenen iki duyarlılık (S4, S5) da
   karar durumunu değiştirmedi.
2. **Karar kuralı yanlış pozitife karşı koruyucu ve büyük etkileri dışlayıcı.** Dört kalıcılık modelinin hiçbirinde sıfır
   etkide "etki var (pozitif)" olasılığı %4'ü aşmıyor (S8; M3'te 0,040, M2'de 0,000). Gözlenen durum 4, M1–M3 altında
   ≈ %15'in üstündeki artışlarla bağdaşmıyor. "Belirsiz" sonuç bilgisiz değildir.
3. **Makale eğilime koşullu keşifsel hesabı ve donör kalıcılığı kanıtını zaten veriyor** (s. 8: regresyon katsayıları
   0,30 / 0,05; beklenen A +0,044, B −0,082). E-03'ün özü okura ulaşmış durumda; eksik olan güç cümlesinin bağlanması.
4. **Açıklık:** birincil sonucun seçim zamanı, tur 1 tahminleri, dokuz sapma, YZ kullanımı makalede yazılı; olumsuz ML
   sonucu ve öğrenici duyarlılığı gizlenmemiş.
5. **Hesap doğruluğu iki bağımsız uygulamayla:** eleştirmenin statsmodels'i ve benim statsmodels + numpy IRLS'im birincil
   sayıları ve eğilim yüzdeliğini (%99,94) aynı buldu.
6. **Bütünlük korumaları çalışıyor:** E-01'deki hata, korumanın kendisi tarafından yakalandı; SHA kapıları (plan, panel,
   15 plasebo, ML eki) gerçek.
7. **Kullanıcı kararlarına saygı:** eleştirmen 11 il, `kaza_g5p`, SDID ve ML rollerini yeniden tartışmamış; E-05 ve E-08
   açıkça "seçim eleştirilmiyor" diyor. Kullanıcı kararını yeniden açan bulgu yok.

## 5. Önceki turlarda açılmış ya da ele alınmış maddeler

| Bulgu | Önceki tur | Durum |
|---|---|---|
| E-02 | tur1 N05 (yalnız 2023) | Kapsam genişletildi; yeni ve geçerli |
| E-03 | plan §6 uyarısı; tur3a S3-03 | Hesap tur3a'nınki; makalede kısmen var (s. 8) |
| E-04 | tur2 P2-01 (beyan) | Beyan yapılmış; yalnız Öz ifadesi yeni |
| E-08 | tur2 V2-18 / A-06 | Açık kalmış (süreç kaçağı) |
| E-10 | tur3b S3b-11 | Açık |
| E-13 | tur1 N18, hakem #6 | Sivrice LOO ile ele alınmış; beyan eksik |
| E-14 | tur3b S3b-06 | Açık |
| E-15 | tur3b S3b-05 | Bulgular'da uygulanmış, Tartışma/Sonuç'ta kısmen |
| E-18 | tur2 A-06, A-08 | Açık |

## 6. Genel karşı hüküm

**Eleştirmenin "büyük düzeltme (major revision)" hükmüne katılmıyorum. Önerdiğim hüküm: küçük düzeltme (minor
revision); aşağıdaki 9 kalem teslimden önce zorunlu.**

Gerekçe:
- **P0 yok; ana sonuç doğru ve sağlam.** İki taraf birincil sayıları bağımsız olarak üretti. Eleştirmenin önerdiği yeni
  duyarlılıkların hiçbiri (payda, ESAW, kirlenme) karar durumunu değiştirmiyor.
- **"Yeni analiz gerektiren" dört P1'in hiçbiri tasarım değişikliği gerektirmiyor.** E-02'nin keşifsel satırı ve E-03'ün
  güç aralığı bu turda hesaplandı (S4, S8); makaleye birer cümle olarak girer. E-04 Öz'de 2–3 sözcük. E-05'in mekanizma
  iddiası yanlış; gereken, Giriş'te bir sözcük ve Tartışma'da bir açıklama cümlesi.
- **Haklı P1'ler küçük metin düzeltmeleridir.** E-07 tek gerçek P1'dir (hukuki yanlış aktarım). E-01 bir komut ve bir
  hücre; E-06, E-08, E-09 birer cümle.
- **Eleştirmenin bazı hükümleri yanlış ya da abartılı** (§3): E-05 mekanizması, E-03'ün tek modeli genellemesi, E-12
  sayısı, E-16 okuması.

**Teslim öncesi zorunlu kalemler:**
1. E-07 (6331 cümlesi + künye).
2. E-01 (manifest `--write`, `pytest` 130/130, Tablo 2).
3. E-04 (Öz/Abstract'ta "bu kestiricilerle").
4. E-03 (güç cümlesine kalıcılık aralığı %11–27).
5. E-08 (ESAW cümlesi).
6. E-06 (tahmin hedefi adı + sınırlılık).
7. E-05 (Giriş'te "en sık" çıkar; Tartışma'da açıklama).
8. E-12 (SDID ağırlık cümlesi, 52/60).
9. E-20 (Komşu-10 yuvarlamaları, Tablo 6 notu).

Önerilen (zorunlu değil): E-02 keşifsel satır, E-09, E-10, E-11, E-13, E-14, E-15 metin düzeltmeleri; depo tarafında
E-17, E-18, E-19.

---

**Yeniden üretim:**
`C:\Users\samic\deprem-isg\.venv\Scripts\python.exe C:\Users\samic\AppData\Local\Temp\claude\s\573917913011\scratchpad\tur4\s1_imput.py`
(≈ 1 dk) ve aynı klasörde `s2_guc.py` (plasebo eğilimleri `plasebo_egilim.npy` olarak önbelleğe alınır; ilk koşu
≈ 2 dk). İkisi de yalnız `data/processed/` ve `data/interim/plasebo/`'yu okur.
