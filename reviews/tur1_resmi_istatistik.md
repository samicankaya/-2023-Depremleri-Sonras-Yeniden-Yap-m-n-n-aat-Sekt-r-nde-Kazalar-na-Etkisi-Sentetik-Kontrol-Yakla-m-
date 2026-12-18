# Tur 1: Resmî istatistik denetimi (il × yıl paneli)

**Denetlenen:** `data/processed/panel_il_yil.csv` (81 il × 2016–2025)
**Denetim tarihi:** 2026-12-18
**Yöntem:** Projenin ayrıştırıcısı (`src/deprem_isg/sgk.py`, `external.py`) kullanılmadı. Ham Excel, XLS, JSON ve PDF dosyaları ayrı yazılmış betiklerle okundu. Betikler `C:/Users/samic/AppData/Local/Temp/claude/s/787286598575/scratchpad/review_resmi/` klasöründe: `indep.py`, `cmp.py`, `t110.py`, `t111.py`, `pdf.py` ve diğerleri.
**Kapsam:** Hiçbir kod ya da veri dosyası değiştirilmedi.

Hücre referanslarındaki kısaltmalar:
- **"B3 {yıl}"**: `data/raw/sgk/` altındaki o yılın "YILLIK BÖLÜM 3(-1) İş Kazası ve Meslek Hastalığı İstatistikleri" dosyası.
- **"B1 {yıl}"**: o yılın "YILLIK BÖLÜM 1 Sigortalı ve İş Yeri İstatistikleri" dosyası.
- **Referans biçimi**: `dosya | sayfa | hücre`.

---

## 1. Özet: en kritik 5 bulgu

1. **KRİTİK: 2016 paydası stajyer ve kursiyerleri içeriyor, sonraki yıllar içermiyor.**
   - 2016 `sigortali` toplamı 13.775.188'dir (B1 2016 | TABLO-1.11 | FW95).
   - SGK'nın sonraki yıllıklarda yayımladığı revize 2016 değeri 13.415.843'tür (B1 2025 | TABLO-1.2 | C8). Fark 359.345 kişidir ve bu, 2016 stajyer/kursiyer sayısına birebir eşittir (TABLO-1.2 | C13).
   - 2016 değerleri 81 ilin tamamında yukarı yanlı, sapma −%0,3 ile −%10,9 arasında. En büyük sapmalar: Ankara −131.277 (−%10,9), Ardahan −%10,8, Van −%10,8, Kilis −%9,3.
   - Sonuç: 2016'daki tüm `*_100k` oranları aşağı yanlı ve il bazında farklı ölçüde. Bu, sentetik kontrolün ön dönem uyumunu doğrudan bozar.
2. **KRİTİK: 2023'te paydada ulusal bir kırılma var (EYT).**
   - Zorunlu 4/a sigortalı sayısı 17.332.991'den 16.406.420'ye düştü (−926.571).
   - Aynı yıl yaşlılık aylığı alan sayısı +1,81 milyon arttı. Önceki yıllarda bu artış yılda yaklaşık 0,2 milyondu.
   - Düşüş il bazında çok farklı: OHAL dışı illerde medyan −%6,0, aralık −%17,2 (Hakkari) ile +%1,2. Bir önceki yıl (2021→2022) medyan +%6,9 idi.
   - Kırılma tam tedavi yılına denk geliyor ve iller arasında homojen değil. Bu yüzden 2023+ oranlarındaki değişimin bir kısmı yalnızca paydadan kaynaklanıyor olabilir.
3. **YÜKSEK: 2018 şiddet kırılımı tutarsız.**
   - Ulusal düzeyde 2018'de "çalışır" payı %80,6 (diğer yıllarda %51–61), 5+ gün payı %13,2 (diğer yıllarda %22–35).
   - `kaza_g5p` 2017'de 118.410, 2018'de 56.975, 2019'da 112.802. `gig_gun` 2017'de 4,0 milyon, 2018'de 2,49 milyon.
   - Bozulma il bazında farklı: g5p için 2018 / ort(2017, 2019) oranı 0,27 ile 3,45 arasında.
   - Kalite raporu bunu yakalamamış, çünkü yalnızca `kaza` ve `olum` değişkenlerini taramış.
4. **YÜKSEK: 2023'te deprem ölümleri iş kazası ölümü olarak sayılmış.** Bu durum `olum` sonuç değişkenine mekanik bir tedavi etkisi ekliyor.
   - Şubat 2023'te ulusal iş kazası ölümü 221 (B3 2023 | Tablo 3.1.13 | E8). Diğer yıllarda Şubat 88–165 arasında.
   - Mevsimselliğe göre beklenen değerin üzerindeki fark yaklaşık 87 (makul aralık 55–107).
   - Materyal kodu 20.03 "Doğal afetler (… deprem …)" altında 2023'te 12 ölüm var (Tablo 3.1.22 | T197). Diğer yıllarda bu sayı 0–5.
   - Hatay'da ölüm 23'ten 57'ye, Kahramanmaraş'ta 18'den 61'e çıktı.
5. **YÜKSEK/ORTA: Pay ile payda aynı kitleyi kapsamıyor ve kaza artışının büyük kısmı bildirim kaynaklı görünüyor.**
   - Kaza sayıları (pay) 4/1-a kapsamındaki herkesi içeriyor: stajyer/kursiyer 1,1–1,5 milyon, çırak 0,3–0,64 milyon. Bu gruplar zorunlu sigortalı paydasında yok.
   - 18 yaş altı kazalar 2020'de 2.922 iken 2025'te 20.836'ya çıktı.
   - 2016→2025'te toplam kaza 2,68 kat, "çalışır" kategorisi 3,2 kat arttı. 5+ gün kazalar ise yalnızca 1,68 kat arttı.
   - Ham `kaza` serisi tutarlı bir risk ölçüsü değil. Ana sonuç olarak `kaza_g5p` (2018 hariç) ya da `olum` önerilir.

Bu beş maddenin dışında panel ham kaynaklara **sayısal olarak sadık**:
- 7.614 hücrelik tam bağımsız karşılaştırmada SGK değişkenlerinin, `ruhsat_daire` ve `net_goc_hizi` değerlerinin hepsi birebir tuttu.
- Tohumlu 49 hücrelik örneklemde 49/49 uyuştu.
- Tek sayısal sapma CSV yazımındaki `%.6g` yuvarlaması (en fazla 49 kişi; bkz. R-10).
- **Sorunlar okuma hatası değil, tanım ve kırılma sorunları.**

---

## 2. Bulgular tablosu

| ID | Önem | Bulgu | Kanıt | Önerilen düzeltme |
|---|---|---|---|---|
| R-01 | **KRİTİK** | 2016 `sigortali` (ve dolayısıyla 2016'daki tüm `*_100k`, `sigortali_nufus`, `insaat_payi`) stajyer ve kursiyerleri içeriyor. 2017+ içermiyor. Panel B1 2016 Tablo 1.11'den okunuyor; SGK bu tabloyu sonradan revize etti. | B1 2016 \| TABLO-1.11 \| FW95 = 13.775.188. B1 2025 \| TABLO-1.2 \| C8 (2016 zorunlu) = 13.415.843; C13 (2016 stajyer-kursiyer) = 359.345; 13.775.188 − 13.415.843 = 359.345. Metaveri (B1 2023 \| METAVERİ \| B16): "2017 yılı öncesine ait zorunlu sigortalı verilerinden de stajyer ve kursiyer sayıları ayrıştırılmıştır". Revize il değerleri B1 2019+ \| TABLO-1.10'da, ör. B1 2020 \| TABLO-1.10 \| H8 Adana 2016 = 291.988 (panel 296.955). 81 ilin hepsinde fark var: Ankara −131.277 (−%10,88), Ardahan −%10,81, Van −%10,78, Kilis −%9,27, Hakkari −%7,21, Karabük −%5,99, Şanlıurfa −%5,3. 2017 ve 2019–2025 Tablo 1.10 ile birebir aynı. | 2016 `sigortali` için B1 2019+ Tablo 1.10'daki revize il değerlerini kullanın ve Σil = 13.415.843 kontrolü ekleyin. 2016 `insaat_sigortali` ve `isyeri` için revize kaynak bulunamadı. Bu nedenle ya 2016'yı ön dönemden çıkarın ya da inşaat payını 2016'da ilin revize/ham oranıyla ölçekleyin ve bunun varsayım olduğunu belirtin. Analizi 2017–2025 ile duyarlılık testi olarak da raporlayın. |
| R-02 | **KRİTİK** | 2023'te zorunlu sigortalı paydasında ulusal ve il bazında heterojen kırılma var. Tedavi yılıyla çakışıyor. | Ulusal: B1 2023 \| TABLO-1.11 Genel toplam 16.406.420, B1 2022 aynı hücre 17.332.991. Pasif yaşlılık aylığı: B1 2025 \| TABLO-1.2 \| I17/J17 vs I8/J8, 6.275.341 → 8.087.506 (+1,81 M); önceki yıllarda yılda yaklaşık +0,17–0,20 M. İl dağılımı (panel, 2022→2023 % değişim): OHAL dışı 70 il medyan −%6,0, çeyrekler arası −%8,1 / −%2,9, en düşük Hakkari −%17,2, Gümüşhane −%15,5, Kars −%12,9, Ağrı −%12,5. OHAL: Hatay −%13,1, Malatya −%12,1, K.Maraş −%10,6, Adıyaman +%14,7. Karşılaştırma için 2021→2022 medyanı +%6,9. İkincil kaynak (Sözcü, "Emekli sayısı arttı çalışanlar azaldı"): "Aralık 2023 sonu itibarıyla prim ödeyen kayıtlı işçi sayısında 927 bin" azalma; EYT ile "işyerleri hızla boşalınca". | 2023+ oranlarını yorumlamadan önce bir payda duyarlılık analizi yapın. Seçenekler: (i) payda olarak 2022 sigortalı sayısını sabit tutun; (ii) nüfus tabanlı oranları (`*_100k_nufus`) ana sonuçla birlikte raporlayın; (iii) sentetik kontrolde 2023 payda değişimini öngörücü olarak ekleyin. Emekli olup çalışmaya devam edenlerin (SGDP) kaza payında kalıp zorunlu sigortalı paydasından çıktığı **doğrulanamadı**: metaveride bu konuda açık ifade yok. SGK'dan yazılı teyit isteyin. |
| R-03 | **YÜKSEK** | 2018 şiddet kırılımı (`kaza_calisir`, `kaza_gun0` … `kaza_g5p`) ve `gig_gun` diğer yıllarla karşılaştırılamaz. Bozulma il bazında farklı. | B3 2018 \| Tablo 3.1.4 (4a) \| satır 90 (Toplam): çalışır payı %80,6 (2016–2025'in diğer yıllarında %51–61), 5+ gün payı %13,2 (diğerlerinde %22–35). `kaza_g5p` ulusal toplamı: 2017'de 118.410, 2018'de 56.975, 2019'da 112.802. `gig_gun`: 2017'de 4,0 M, 2018'de 2,49 M. İl bazında g5p 2018 / ort(2017, 2019) oranı en düşük 0,27 (Bitlis), en yüksek 3,45 (Ardahan), medyan 0,47; `gig_gun` için 0,38–2,68. Toplam `kaza` serisinde böyle bir kırılma yok. 2018–2025 İK metaverisinde yöntem değişikliği notu yok. | 2018'de `kaza_g5p`, `kaza_g5p_100k`, `gig_gun` ve `gig_gun_kaza` için eksik değer (NA) kullanın ya da bu değişkenlerle yapılan analizlerde 2018'i ön dönemden çıkarın. Kalite raporunun 6. bölümündeki taramayı tüm sonuç değişkenlerine genişletin. |
| R-04 | **YÜKSEK** | Deprem ölümleri iş kazası ölümü olarak kaydedilmiş. `olum` serisindeki 2023 OHAL etkisinin bir kısmı İSG politikası ya da yeniden yapım riskinden değil, depremin doğrudan kendisinden geliyor. | Aylık ulusal ölüm (B3 2023 \| Tablo 3.1.13 \| E7–E18): Oca 143, **Şub 221**, Mar 152 … Ara 160. Diğer yıllarda Şubat: 2016'da 89, 2017'de 105, 2018'de 124, 2019'da 88, 2020'de 91, 2021'de 97, 2022'de 93, 2024'te 165, 2025'te 123. Şubat / diğer ayların ortalaması oranı 9 yılın ortalamasında 0,844 (aralık 0,72–1,05). Buna göre 2023 için beklenen Şubat değeri 134, fazla ölüm ≈87 (aralık 55–107). Materyal tablosu (B3 2023 \| Tablo 3.1.22 \| satır 197, kod 20.03 "Doğal afetler (… deprem …)"): T197 = 12 ölüm, Q197 = 127 kaza; diğer yıllarda bu satırda 0–5 ölüm. Sapma kodu 33 ("Maddi aracın kayma, düşme, çökmesi – yukarıdan", Tablo 3.1.21) ölümleri: 2022'de 62, **2023'te 129**, 2024'te 77. Şubat kazaları ise düştü: Şubat/Ocak oranı 2023'te 0,882, 2021'de 0,975, 2022'de 0,981, 2024'te 1,018 (Tablo 3.1.11, sütun Q). İl düzeyinde Hatay 23 → 57 (E36), K.Maraş 18 → 61 (E51). | `olum` için şu duyarlılık analizlerini yapın: (i) 2023'ü dışarıda bırakın; (ii) 2023 OHAL ölümlerinden il bazında deprem payını düşün. İl × ay ya da il × materyal kırılımı yoksa bunu SGK'dan talep edin; olmazsa sınır analizi yapın. Etkiyi "İSG etkisi" yerine "deprem + yeniden yapım toplam etkisi" olarak etiketleyin. Ulusal ölüm artışı yalnızca OHAL'de değil: OHAL dışında da 1.318'den 1.647'ye çıktı (+%25). Ulusal ortak şoku kontrol grubunun da taşıdığını not edin. |
| R-05 | **YÜKSEK / ORTA** | Pay ile payda aynı kitleyi kapsamıyor. Kaza sayısı stajyer, kursiyer ve çırakları da içeriyor, `sigortali` ise yalnızca zorunlu sigortalıları. Paydada olmayan bu gruplar zamanla ve iller arasında farklı hızda büyüyor. | B1 2025 \| TABLO-1.2: stajyer-kursiyer 1,1–1,5 M; çırak 0,30–0,64 M (2022'de 636 bin). 18 yaş altı iş kazası (B3 2023 \| Tablo 3.1.8; en küçük yaş grubu 14): 2016'da 6.164 (%2,2), 2020'de 2.922, 2023'te 15.120, 2025'te 20.836 (%2,7). 60+ yaş payı %0,6'dan %1,5'e çıktı. | Paydayı "zorunlu + stajyer/kursiyer + çırak" olarak genişletmek il düzeyinde mümkün değil (il kırılımı bulunamadı; **doğrulanamadı**). En azından yaş kırılımlı ulusal tabloyla 18 yaş altı kazaların payını izleyin. Ana analizde bu sorundan az etkilenen sonuçları (`olum`, `kaza_g5p`) öne çıkarın. |
| R-06 | **ORTA** | 2016→2025 kaza artışının (2,68 kat) büyük kısmı hafif (çalışır) kazalardan geliyor. Bu, bildirim davranışında bir değişime işaret ediyor. | Panel ulusal toplamları: `kaza` 2,68 kat, `kaza_calisir` 146 bin → 468 bin (3,2 kat), `kaza_g5p` 1,68 kat, `sigortali` 1,23 kat. İK metaverisi 2018–2025 arasında, güncelleme tarihi dışında aynı metin; yöntem notu yok (B3 2018–2025 \| Metaveri İK). Nedenin bildirim artışı mı yoksa gerçek risk mi olduğu **doğrulanamadı**. | `kaza_100k` serisini risk göstergesi olarak değil, "bildirilen kaza" olarak adlandırın. Ana sonuç olarak `kaza_g5p_100k` (ESAW tanımına yakın) ve `olum_100k` kullanın. Bildirim yoğunluğu farklarını yakalamak için il sabit etkileri ve sentetik kontrol ağırlıklarının ön dönem uyumunu raporlayın. |
| R-07 | **ORTA** | Paneldeki `ohal` göstergesi 11 ili içeriyor ve Elazığ bunlardan biri. Resmî OHAL kararı 10 ili kapsıyor ve Elazığ'ı içermiyor. | Panel: `ohal==1` illeri Adana, Adıyaman, Diyarbakır, **Elazığ**, Gaziantep, Hatay, Malatya, Kahramanmaraş, Şanlıurfa, Kilis, Osmaniye. Cumhurbaşkanı Kararı 6785 (RG 08.02.2023, sayı 32098), alomaliye.com'daki metne göre: "Adana, Adıyaman, Diyarbakır, Gaziantep, Hatay, Kahramanmaraş, Kilis, Malatya, Osmaniye ve Şanlıurfa illerinde … 8/2/2023 … saat 01.00'dan itibaren üç ay süreyle". Elazığ Valiliği açıklamasına (sol.org.tr haberi) göre Elazığ OHAL kapsamında değil, ancak "genel hayata etkili afet bölgesi" ve SGK mücbir sebep kapsamında. SBB Tablo 11 ve Tablo 20 ise Elazığ'ı 11 deprem ilinden biri olarak listeliyor. | Değişkenin adını `deprem11` yapın ya da veri sözlüğüne "OHAL 10 il + Elazığ (SBB 11 il tanımı)" diye yazın. Elazığ hariç bir duyarlılık analizi ekleyin. |
| R-08 | **ORTA** | 2016→2017 arasında doğu illerinde zorunlu sigortalı sayısı ortalamanın çok üstünde arttı. Revize 2016 tabanıyla 81 ilin medyanı +%10,5, ama bazı illerde artış çok daha yüksek: Ardahan +%69,2, Hakkari +%69,0, Şırnak +%49,1, Siirt +%47,0, Bitlis +%42,0, Mardin +%39,7. Bu iller aynı zamanda 2017–2018'de kaza sıçraması görülen iller (bkz. §3.6). | Panel `sigortali` 2017 / revize 2016 (B1 2019+ \| TABLO-1.10). Ör. Hakkari 2016 panel 14.494, 2017'de 22.723. Nedeni **doğrulanamadı**: metaveride ya da tablo dipnotlarında açıklama bulunamadı. | Sentetik kontrol donör havuzunda bu illerin ön dönem davranışını ayrıca inceleyin. Ön dönemi 2017'den başlatmak R-01'i de çözer. |
| R-09 | **ORTA** | 2016 ve 2017 ölüm tablolarında "yıl içinde kaza geçirip aynı yıl ölen" dipnotu yok; 2016 metaverisi farklı bir ölüm penceresi tarif ediyor. 2016/2017 `olum` tanımının 2018+ ile aynı olduğu **doğrulanamadı**. | 2018+ dipnotu, ör. B3 2023 \| Tablo 3.1.5 (4a) \| A89: "yıl içinde iş kazası geçirip yine aynı yıl içinde ölenler". B3 2016 \| Tablo 3.19 ve B3 2017 \| Tablo 3.1.6'da bu dipnot yok. B3 2016 metaverisi B10: "kazayı izleyen günden itibaren bir yıl içinde ölüm". | Ölüm serisinde 2016–2017 / 2018 sınırında bir kırılma testi yapın. SGK'dan tanım teyidi isteyin. |
| R-10 | **DÜŞÜK** | CSV yazımı tüm ondalık sayıları 6 anlamlı basamağa yuvarlıyor; bu da tamsayı sütunlarını bozuyor. | `scripts/build_panel.py` satır 54: `float_format="%.6g"`. `nufus` sütununda 206 hücrede fark var, en fazla 49 kişi (göreli 5e-6). Ör. İstanbul 2022: panel 15.908.000, ham 15.907.951; İstanbul 2025: panel 15.754.100, ham 15.754.053 (`ic_goc_2025.xls` satır 38 sütun B). `gsyh_milyon_tl` 2016 Σ: panel 2.629.989, ham 2.629.988. | Tamsayı sütunlarını `Int64` olarak yazın ya da `float_format` değerini kaldırın veya `%.10g` yapın. Sonuçlara etkisi ihmal edilebilir, ama "ham veriyle birebir" iddiası şu an teknik olarak doğru değil. |
| R-11 | **DÜŞÜK** | 2018'de iki il arasında küçük bir geriye dönük yeniden dağıtım var. | B1 2019+ \| TABLO-1.10, 2018 sütunu: plaka 12 −2, plaka 13 +2 (panelle farkı). | Panel, R-01 düzeltmesi yapılırken tümüyle Tablo 1.10'dan (en son yıllık) okunursa bu da kendiliğinden düzelir. |
| R-12 | **DÜŞÜK (bilgi)** | OHAL'deki ölüm toplamının 2023, 2024 ve 2025'te 319'a eşit olması bir hata değil, tesadüf. İl değerleri her yıl farklı. | B3 2023/2024/2025 \| Tablo 3.1.5 (4a) \| E sütunu. 2023: 45, 11, 30, 17, 52, 57, 14, 61, 18, 3, 11 (plaka 1, 2, 21, 23, 27, 31, 44, 46, 63, 79, 80). 2024: 50, 19, 30, 12, 65, 50, 20, 30, 23, 2, 18. 2025: 43, 19, 36, 12, 48, 73, 21, 37, 18, 0, 12. Her yılın toplamı 319. | İşlem gerekmiyor. Kalite raporuna "ham veriyle doğrulandı, tesadüf" notu eklenebilir. |
| R-13 | **DÜŞÜK** | NACE Rev.2.1 geçişi (2025) inşaat (41–43) toplamlarını iki haneli düzeyde etkilemiyor. Ancak 2025 metaverisi hâlâ "NACE Rev.2" diyor. | B1 2025 \| TABLO-1.11 \| B6: "NACE Rev.2.1 Sınıflandırmasına Göre". B1 2025 \| TABLO-1.16 (Rev.2) \| H46+I46 = 1.505.746 (41), H47+I47 = 315.450 (42), H48+I48 = 305.564 (43); bunlar Tablo 1.11 (Rev.2.1) ulusal 41–43 değerleriyle birebir aynı. Rev.2.1'de kod 45 kaldırılmış (2024 Tablo 1.11'de var, 2025'te yok). Kod 95'teki sigortalı 2024'te 50.578, 2025'te 217.867'ye çıkmış (motorlu taşıt onarımı 95'e taşınmış). B1 2025 \| METAVERİ \| B75/B79 ve B3 2025 \| Metaveri İK \| B26 hâlâ "NACE Rev.2" diyor. 41'in etiketi değişmiş: "İkamet amaçlı olan ve ikamet amaçlı olmayan binaların inşaatı". | `insaat_sigortali` için işlem gerekmiyor. 45 ya da 95'i kullanan bir değişken eklenirse 2025 kırılmasını not edin. |
| R-14 | **ORTA (açık soru)** | `ruhsat_daire` serisi, deprem bölgesindeki kamu afet konutlarını kapsamıyor olabilir. | Panel Σ2023–2025 ruhsat ile SBB 2026 Tablo 10 kura konutu karşılaştırması: Hatay 107.707 / 146.553, Malatya 71.048 / 75.572. Buna karşılık Adana 56.066 / 12.073, Şanlıurfa 63.299 / 13.409. Hatay'da kurası çekilen konut, üç yılın toplam yapı ruhsatından fazla. TÜİK yapı izni istatistiğinin AFAD/TOKİ afet konutlarını kapsayıp kapsamadığı **doğrulanamadı**. | TÜİK yapı izni metaverisinde kamu ve afet konutlarının kapsamını kontrol edin. `ruhsat_daire` değişkenini yeniden yapım yoğunluğunun vekili olarak kullanmadan önce bunu teyit edin. `kura_konut_1000` değişkenini ayrı bir doz değişkeni olarak koruyun. |
| R-15 | **DÜŞÜK** | SBB hasar CSV'si PDF'lerle tutarlı. Yalnızca Elazığ'daki orta hasarlı konut değeri PDF'teki yazım hatasından türetilmiş; türetme doğru. | 88 hücre (11 il × 8 sütun) PDF'ten otomatik okunup karşılaştırıldı; tek fark Elazığ `konut_orta_2023`: CSV 1.523, PDF (2023 raporu s.38, Tablo 20) "15.22". Bölge toplamı 131.577 ve CSV toplamı 131.577 eşit, dolayısıyla 1.523 doğru türetilmiş. Diğer tüm sütunların toplamı PDF'teki toplamlarla aynı: 2.618.697 / 518.009 / 1.279.727 / 632.667 / 108.383 / 21.690. Kura konutu: CSV Σ 432.828 + Sivas 164 + Kayseri 288 + Bingöl 89 + Tunceli 298 (= 839) = 433.667 (2026 raporu s.26, Tablo 10). Not: `load_hasar` içindeki beklenen toplamlar CSV yazarı tarafından sabit kodlanmış, bağımsız bir kontrol değil; bu denetim o eksikliği kapatıyor. | Elazığ 1.523 değerinin türetildiğini veri sözlüğüne yazın (KAYNAK.md'de zaten var). |

---

## 3. Doğrulama ayrıntıları

### 3.1 Tam bağımsız karşılaştırma

- Bağımsız okuyucu (`indep.py`) ham dosyalardan 9.720 kayıt üretti. Karşılaştırma `cmp.py` ile yapıldı.
- Karşılaştırılan hücreler: `kaza`, `kaza_g5p`, `olum`, `gig_gun`, `sig_ik`, `sigortali`, `insaat_sigortali`, `nufus` ve `ruhsat_daire` için 810'ar il-yıl; `net_goc_hizi` için 324 il-yıl (2022–2025). Toplam 7.614 hücre.
- Sonuç:
  - `nufus` dışındaki tüm değişkenler birebir uyuştu. `net_goc_hizi` göreli toleransla karşılaştırıldı, en büyük göreli fark 4,4e-6.
  - `nufus`'taki 206 farkın tamamı `%.6g` yuvarlamasından kaynaklanıyor (R-10).
- Tablo numaraları yıla göre değişiyor ve bağımsız okuyucu bunu doğru eşledi:
  - 2016: kaza 3.2, ölüm 3.19, geçici iş göremezlik 3.6, sürekli iş göremezlik 3.11
  - 2017: 3.1.5 / 3.1.6 / 3.1.7 / 3.1.33
  - 2018–2025: 3.1.4 / 3.1.5 / 3.1.6 / 3.1.32

### 3.2 Nüfus (Eurostat ile TÜİK)

- Panel nüfusu Eurostat `demo_r_pjanaggr3`'ten (1 Ocak, t+1) alıyor; 2025 için TÜİK yıl sonu değeri kullanılıyor.
- Eurostat'ın t+1 değeri ile TÜİK yıl sonu nüfusu 2022–2024'te birebir aynı (en büyük fark 0).
- Eurostat JSON'unda TR NUTS3 için 2016+ yıllarında bayrak (status) yok (taranan dosya: `data/raw/external/eurostat/demo_r_pjanaggr3.json`, güncelleme 2026-12-10).
- Hizalama doğru.

### 3.3 GSYH

- `nama_10r_3gdp_MIO_NAC.json`: unit = "Million units of national currency", yani cari fiyatlarla milyon TL. Seri 2024'te bitiyor (güncelleme 2026-02-10). TR NUTS3 için 2016+ yıllarında bayrak yok.
- `nama_10r_3gdp_PPS_HAB.json`: unit = "Purchasing power standard (PPS, EU27 from 2020), per inhabitant".
- Paneldeki birimler veri sözlüğüyle (satır 78–79) tutarlı. 2025 değerleri boş, bu doğru.
- **Uyarı:** `gsyh_milyon_tl` nominal. 2016–2024 arasında Σ 2,63 milyon milyon TL'den 44,6 milyon milyon TL'ye çıkıyor (17 kat), yani deflate edilmeden öngörücü olarak kullanılamaz. Yıllar arası karşılaştırma için `gsyh_kisi_pps` ya da il payı / logaritma ve yıl etkisi kullanılmalı.

### 3.4 Yapı izni

- `yapi_izni_il_daire_2010_2026.xls` ruhsat bloğu: her yıl için yıllık satır = dört çeyreğin toplamı. 2010–2025 arasında 81 il + Toplam sütununda en büyük fark 0.
- 2025 yıllık ruhsat toplamı 1.191.170 (satır 19).
- Not: daha önce gözlenen 692.333 değeri kullanma izni (iskân) bloğuna ait. Panel ruhsat bloğundan doğru okuyor (bkz. örneklem satır 41–45).

### 3.5 Ölüm tanımları (yıl içinde ölen ile ölüm geliri)

- `olum` (Tablo 3.1.5, E sütunu) o yıl kaza geçirip aynı yıl ölenleri sayıyor (2018+ dipnotu).
- Ölüm geliri tablosu (B3 2023 \| Tablo 3.1.39) hak sahibi ve dosya sayıyor ve geçmiş yıllarda ölenleri de içeriyor (dipnot: 5510 md. 20).
- 2023'te ölüm geliri dosyası TR toplamı 2.464 (C88), yıl içinde ölen 1.966.
- Hatay ve K.Maraş'ta 2023 ölüm geliri dosyası sırasıyla 36 ve 34, yani önceki yıllardan düşük; buna karşılık yıl içinde ölen sırasıyla 57 ve 61.
- Seriler (TR / Hatay / K.Maraş): 2017'de 2962/52/40, 2022'de 2947/56/52, 2024'te 2829/58/39, 2025'te 2798/76/38.
- Ölüm geliri sonuç değişkeni olarak **kullanılmamalı**: kayıt gecikmesi var ve geçmiş yılları kapsıyor.

### 3.6 Aykırı sıçramalar (kalite raporu §6'dan 12 tanesi ham veride incelendi)

Tüm değerler ham hücreden yeniden okundu ve panelle aynı. Sıçramaların hiçbiri ayrıştırma hatası değil.

| # | İl / yıl / değişken | Ham hücre | Eşlik eden kanıt | Olay |
|---|---|---|---|---|
| 1 | Bartın 2022 `olum` 48 (2021'de 3, 2023'te 5) | B3 2022 \| Tablo 3.1.5 (4a) \| E79 | `olum_k` = 0 (48'in tamamı erkek) | 14 Ekim 2022 Amasra (Bartın) maden ocağı patlamasında 41–43 madenci öldü (NTV, Evrensel haberleri). Büyüklük ve tarih uyumlu, ancak SGK tablosunda olay kırılımı olmadığı için hücreyle eşleştirme **çıkarım**. |
| 2 | Balıkesir 2024 `olum` 47 (2023'te 35, 2025'te 23) | B3 2024 \| Tablo 3.1.5 (4a) \| E15 | `olum_k` 2024 = 8 (2016–2025'in diğer yıllarında 0–6) | 24 Aralık 2024 Karesi patlayıcı fabrikası patlamasında resmî rakamla 11 kişi öldü, NTV'ye göre 8'i kadın, 3'ü erkek. Kadın ölüm sayısıyla uyum güçlü, ancak hücre eşleştirmesi **çıkarım**. |
| 3 | Hatay 2023 `olum` 57 (2022'de 23) | B3 2023 \| Tablo 3.1.5 (4a) \| E36 | Şubat ulusal fazlası ve 20.03 deprem kodu (R-04) | 6 Şubat 2023 depremleri. İl bazında deprem payı **doğrulanamadı**. |
| 4 | K.Maraş 2023 `olum` 61 (2022'de 18), 2024'te 30 | B3 2023/2024 \| Tablo 3.1.5 (4a) \| E51 | Aynı; 2024'te normale dönüş, `insaat_sigortali` 18.278 → 31.565 → 46.100 | 2023: deprem. 2024: olay **doğrulanamadı**. |
| 5 | Artvin 2022 `kaza` 572 (2021'de 1.522) | B3 2022 \| Tablo 3.1.4 (4a) \| Q14 | `insaat_sigortali` 10.131 → 5.973; `sigortali` 29.738 → 27.578; `olum` 11 → 2 | Büyük bir inşaat işinin bitmesiyle uyumlu. Proje adı **doğrulanamadı**. |
| 6 | Ardahan 2019–2020 `kaza` 282 → 88 → 26 | B3 2018/2019/2020 \| Tablo 3.1.4 (4a) \| Q81 | `insaat_sigortali` 2016'da 2.254, 2017'de 5.587, 2018'de 4.803, 2019'da 1.099; `sigortali` 12.675 → 8.891 | Geçici bir inşaat yoğunlaşmasıyla uyumlu. Olay **doğrulanamadı**. 2018 g5p = 95 (R-03 bozulması). |
| 7 | Şırnak 2017 `kaza` 300 (2016'da 117), `olum` 24 (2016'da 11) | B3 2017 \| Tablo 3.1.5 (4a) \| Q79; Tablo 3.1.6 (4a) \| E78 | `insaat_sigortali` 4.402 → 10.388; `sigortali` +%48 (R-08) | Olay **doğrulanamadı**. |
| 8 | Adıyaman 2024 `kaza` 2.663 (2023'te 1.209) | B3 2024 \| Tablo 3.1.4 (4a) \| Q8 | `insaat_sigortali` 10.632 (2022) → 23.822 → 41.117; `sigortali` 73.506 → 101.334 | Deprem sonrası yeniden yapımla uyumlu (kura konutu 40.511). |
| 9 | Ağrı 2022 `kaza` 442 (2021'de 177) | B3 2022 \| Tablo 3.1.4 (4a) \| Q10 | `insaat_sigortali` 2.450 → 2.915, `sigortali` +%10,8, `kaza_g5p` 32 → 48. Artış ağırlıkla hafif kazalarda. | Açıklama **doğrulanamadı**. Bildirim kaynaklı olabilir (R-06). |
| 10 | Siirt 2017 `olum` 5 (2016'da 18) | B3 2016 \| Tablo 3.19 \| E61; B3 2017 \| Tablo 3.1.6 (4a) \| E61 | Asıl aykırı değer 2016'daki 18; 2018–2025 arasında 1–8 | 2016 olayı **doğrulanamadı**. Ayrıca R-09 (2016 tanımı). |
| 11 | Sivas 2023 `olum` 9 (2022'de 25) | B3 2022/2023 \| Tablo 3.1.5 (4a) \| E63 | Asıl aykırı değer 2022'deki 25; diğer yıllarda 8–14 | 2022 olayı **doğrulanamadı**. |
| 12 | Hakkari 2018 / Siirt 2018 / Erzincan 2017 `kaza` | B3 2018 \| Tablo 3.1.4 (4a) \| Q36, Q62; B3 2017 \| Tablo 3.1.5 (4a) \| Q30 | Aynı dönemde bu illerde `sigortali` olağan dışı arttı (R-08) | Olay **doğrulanamadı**. Payda büyümesiyle birlikte hareket ediyor. |

Genel değerlendirme:
- Doğu illerindeki küçük tabanlı sıçramalar büyük ölçüde inşaat istihdamıyla birlikte hareket ediyor.
- Ölüm sıçramalarının bir kısmı tek seferlik büyük olaylar (Amasra, Karesi, deprem).
- Sentetik kontrolde tek olaylı iller için şunlar önerilir: ölümlerde birkaç yıllık hareketli ortalama ya da donör havuzundan çıkarma duyarlılığı. Bartın 2022 ve Balıkesir 2024 için ayrıca "olay hariç" duyarlılık analizi yapılmalı.

---

## 4. Örneklem doğrulama tablosu

- **Tohum:** 20261218 (`cmp.py`).
- **Kapsam:** 10 değişkenin her biri için 5 hücre (`net_goc_hizi` için 4 hücre, çünkü yalnızca 2022–2025 var), toplam 49 hücre. 2016–2025 yıllarının hepsi örneklemde var.
- **Tolerans:**
  - Sayım değişkenlerinde mutlak fark 0,5'ten küçük olmalı.
  - `nufus` için göreli fark 1e-6'dan küçük olmalı.
  - `net_goc_hizi` göreli toleransla karşılaştırıldı; en büyük göreli fark 4,4e-6.
- **Sonuç:** 49/49 UYUŞTU.
- Ham veri dosyası: `C:/Users/samic/AppData/Local/Temp/claude/s/787286598575/scratchpad/review_resmi/sample.csv`.
- Referans sütununda dosya adları kısaltıldı; tam adlar `data/raw/sgk/{yıl}/` altında.

| # | değişken | yıl | il | panel | ham | sonuç | ham referans (dosya \| sayfa \| hücre) |
|---|---|---|---|---|---|---|---|
| 1 | kaza | 2022 | 37 Kastamonu | 1,401 | 1,401 | UYUŞTU | B3-1 -(4a).xlsx | Tablo 3.1.4 (4a) | Q43 |
| 2 | kaza | 2016 | 58 Sivas | 1,131 | 1,131 | UYUŞTU | 2016 B3..xlsx | Tablo 3.2 | Q68 |
| 3 | kaza | 2020 | 60 Tokat | 902 | 902 | UYUŞTU | 2020 B3-1 -(4a).xlsx | Tablo 3.1.4 (4a) | Q66 |
| 4 | kaza | 2018 | 20 Denizli | 7,145 | 7,145 | UYUŞTU | 2018 B3-1 (4a).xlsx | Tablo 3.1.4 (4a) | Q26 |
| 5 | kaza | 2024 | 33 Mersin | 19,016 | 19,016 | UYUŞTU | B3-1 -(4a)-2024.xlsx | Tablo 3.1.4 (4a) | Q39 |
| 6 | kaza_g5p | 2022 | 69 Bayburt | 20.0000 | 20.0000 | UYUŞTU | B3-1 -(4a).xlsx | Tablo 3.1.4 (4a) | H75+N75 |
| 7 | kaza_g5p | 2023 | 3 Afyonkarahisar | 666 | 666 | UYUŞTU | B3-1 -(4a).xlsx | Tablo 3.1.4 (4a) | H9+N9 |
| 8 | kaza_g5p | 2025 | 17 Çanakkale | 911 | 911 | UYUŞTU | B3-1 -(4a)-2025.xlsx | Tablo 3.1.4 (4a) | H23+N23 |
| 9 | kaza_g5p | 2024 | 37 Kastamonu | 346 | 346 | UYUŞTU | B3-1 -(4a)-2024.xlsx | Tablo 3.1.4 (4a) | H43+N43 |
| 10 | kaza_g5p | 2017 | 39 Kırklareli | 763 | 763 | UYUŞTU | 2017 B3-1 (4a)..xlsx | Tablo 3.1.5 (4a) | H45+N45 |
| 11 | olum | 2018 | 76 Iğdır | 3.0000 | 3.0000 | UYUŞTU | 2018 B3-1 (4a).xlsx | Tablo 3.1.5 (4a) | E81 |
| 12 | olum | 2020 | 41 Kocaeli | 44.0000 | 44.0000 | UYUŞTU | 2020 B3-1 -(4a).xlsx | Tablo 3.1.5 (4a) | E46 |
| 13 | olum | 2022 | 27 Gaziantep | 46.0000 | 46.0000 | UYUŞTU | B3-1 -(4a).xlsx | Tablo 3.1.5 (4a) | E32 |
| 14 | olum | 2025 | 18 Çankırı | 4.0000 | 4.0000 | UYUŞTU | B3-1 -(4a)-2025.xlsx | Tablo 3.1.5 (4a) | E23 |
| 15 | olum | 2019 | 68 Aksaray | 5.0000 | 5.0000 | UYUŞTU | 2019 B3-1 -(4a).xlsx | Tablo 3.1.5 (4a) | E73 |
| 16 | gig_gun | 2025 | 73 Şırnak | 2,640 | 2,640 | UYUŞTU | B3-1 -(4a)-2025.xlsx | Tablo 3.1.6 (4a) | Y79 |
| 17 | gig_gun | 2018 | 52 Ordu | 7,329 | 7,329 | UYUŞTU | 2018 B3-1 (4a).xlsx | Tablo 3.1.6 (4a) | Y58 |
| 18 | gig_gun | 2016 | 48 Muğla | 40,674 | 40,674 | UYUŞTU | 2016 B3..xlsx | Tablo 3.6 | Y58 |
| 19 | gig_gun | 2019 | 41 Kocaeli | 292,383 | 292,383 | UYUŞTU | 2019 B3-1 -(4a).xlsx | Tablo 3.1.6 (4a) | Y47 |
| 20 | gig_gun | 2020 | 77 Yalova | 33,300 | 33,300 | UYUŞTU | 2020 B3-1 -(4a).xlsx | Tablo 3.1.6 (4a) | Y83 |
| 21 | sig_ik | 2019 | 68 Aksaray | 15.0000 | 15.0000 | UYUŞTU | 2019 B3-1 -(4a).xlsx | Tablo 3.1.32 (4a) | Q74 |
| 22 | sig_ik | 2022 | 16 Bursa | 156 | 156 | UYUŞTU | B3-1 -(4a).xlsx | Tablo 3.1.32 (4a) | Q22 |
| 23 | sig_ik | 2016 | 73 Şırnak | 10.0000 | 10.0000 | UYUŞTU | 2016 B3..xlsx | Tablo 3.11 | Q83 |
| 24 | sig_ik | 2018 | 3 Afyonkarahisar | 26.0000 | 26.0000 | UYUŞTU | 2018 B3-1 (4a).xlsx | Tablo 3.1.32 (4a) | Q9 |
| 25 | sig_ik | 2017 | 19 Çorum | 32.0000 | 32.0000 | UYUŞTU | 2017 B3-1 (4a)..xlsx | Tablo 3.1.33 (4a) | Q25 |
| 26 | sigortali | 2023 | 79 Kilis | 22,229 | 22,229 | UYUŞTU | B1.xlsx | TABLO-1.11 | FD98 |
| 27 | sigortali | 2016 | 14 Bolu | 56,341 | 56,341 | UYUŞTU | 2016 B1.xlsx | TABLO-1.11 | AF95 |
| 28 | sigortali | 2020 | 22 Edirne | 63,689 | 63,689 | UYUŞTU | B1.xlsx | TABLO-1.11 | AT98 |
| 29 | sigortali | 2025 | 81 Düzce | 84,126 | 84,126 | UYUŞTU | B1_2025.xlsx | TABLO-1.11 | FH97 |
| 30 | sigortali | 2022 | 76 Iğdır | 20,470 | 20,470 | UYUŞTU | B1.xlsx | TABLO-1.11 | EX98 |
| 31 | insaat_sigortali | 2020 | 2 Adıyaman | 8,735 | 8,735 | UYUŞTU | B1.xlsx | TABLO-1.11 | F46+F47+F48 |
| 32 | insaat_sigortali | 2023 | 18 Çankırı | 3,735 | 3,735 | UYUŞTU | B1.xlsx | TABLO-1.11 | AL46+AL47+AL48 |
| 33 | insaat_sigortali | 2017 | 48 Muğla | 35,510 | 35,510 | UYUŞTU | 2017 B1.xlsx | TABLO-1.11 | DB44+DB45+DB46 |
| 34 | insaat_sigortali | 2022 | 79 Kilis | 3,487 | 3,487 | UYUŞTU | B1.xlsx | TABLO-1.11 | FD46+FD47+FD48 |
| 35 | insaat_sigortali | 2018 | 74 Bartın | 4,196 | 4,196 | UYUŞTU | 2018 B1.xlsx | TABLO-1.11 | FJ44+FJ45+FJ46 |
| 36 | nufus | 2016 | 58 Sivas | 621,224 | 621,224 | UYUŞTU | demo_r_pjanaggr3.json geo=TR722 time=2017 (1 Ocak 2017 -> yıl sonu 2016) |
| 37 | nufus | 2023 | 44 Malatya | 742,725 | 742,725 | UYUŞTU | demo_r_pjanaggr3.json geo=TRB11 time=2024 (1 Ocak 2024 -> yıl sonu 2023) |
| 38 | nufus | 2021 | 32 Isparta | 445,678 | 445,678 | UYUŞTU | demo_r_pjanaggr3.json geo=TR612 time=2022 (1 Ocak 2022 -> yıl sonu 2021) |
| 39 | nufus | 2024 | 81 Düzce | 412,344 | 412,344 | UYUŞTU | demo_r_pjanaggr3.json geo=TR423 time=2025 (1 Ocak 2025 -> yıl sonu 2024) |
| 40 | nufus | 2018 | 60 Tokat | 612,646 | 612,646 | UYUŞTU | demo_r_pjanaggr3.json geo=TR832 time=2019 (1 Ocak 2019 -> yıl sonu 2018) |
| 41 | ruhsat_daire | 2016 | 75 Ardahan | 625 | 625 | UYUŞTU | yapi_izni xls satır 10 sütun M (yıllık, ruhsat bloğu) |
| 42 | ruhsat_daire | 2024 | 66 Yozgat | 4,775 | 4,775 | UYUŞTU | yapi_izni xls satır 18 sütun CF (yıllık, ruhsat bloğu) |
| 43 | ruhsat_daire | 2021 | 32 Isparta | 4,553 | 4,553 | UYUŞTU | yapi_izni xls satır 15 sütun AQ (yıllık, ruhsat bloğu) |
| 44 | ruhsat_daire | 2019 | 67 Zonguldak | 3,067 | 3,067 | UYUŞTU | yapi_izni xls satır 13 sütun CG (yıllık, ruhsat bloğu) |
| 45 | ruhsat_daire | 2025 | 15 Burdur | 3,124 | 3,124 | UYUŞTU | yapi_izni xls satır 19 sütun X (yıllık, ruhsat bloğu) |
| 46 | net_goc_hizi | 2022 | 1 Adana | -3.1339 | -3.1339 | UYUŞTU | ic_goc_2022.xls satır 5 sütun F |
| 47 | net_goc_hizi | 2023 | 77 Yalova | 34.7696 | 34.7696 | UYUŞTU | ic_goc_2023.xls satır 81 sütun F |
| 48 | net_goc_hizi | 2025 | 6 Ankara | 5.2881 | 5.2881 | UYUŞTU | ic_goc_2025.xls satır 10 sütun F |
| 49 | net_goc_hizi | 2024 | 39 Kırklareli | 3.0043 | 3.0043 | UYUŞTU | ic_goc_2024.xls satır 43 sütun F |

Not: Örneklemdeki `nufus` satırlarının hepsi tuttu. Yuvarlama farkları (R-10) yalnızca büyük nüfuslu illerde ortaya çıkıyor (≥1.000.000; 7 anlamlı basamak gerekir).

---

## 5. Tanım notları

**(a) İl ataması**
- Sigortalı ve işyeri için il ataması işyerinin bulunduğu ile göre yapılıyor: B1 metaverisi B9, "iş yeri bazlı … aylık prim ve hizmet belgeleri".
- İş kazası tablolarında il kriteri (kazanın olduğu il mi, işyerinin tescilli olduğu il mi, SGK il müdürlüğü mü) metaveride ve dipnotlarda **belirtilmemiş**. Bu nedenle **doğrulanamadı**.
- İK istatistiki birimi: "İşverenler, sağlık hizmet sunucuları ve Sosyal Güvenlik İl/Merkez Müdürlükleri".
- Pay ile payda farklı il ölçütü kullanıyorsa, merkezi tescilli büyük işverenlerin bulunduğu illerde (ör. Ankara) oranlar yanlı olabilir. Bu, R-01'deki Ankara −%10,9 revizyonunu da açıklayabilir, ancak **doğrulanamadı**.

**(b) Tablo 1.11 referans dönemi**
- Yıllık dosyadaki tablolarda ve metaveride "Aralık", "ortalama" ya da "itibarıyla" ifadesi yok.
- Ancak 2023 toplamı 16.406.420 ve 2022 toplamı 17.332.991, SGK'nın aylık 4/a zorunlu sigortalı tablosunun "ARALIK – December" satırıyla birebir aynı. Bu tablo alomaliye.com'da "Kaynak: SGK" ibaresiyle yeniden yayımlanmış.
- Sonuç: Tablo 1.11 **Aralık stoku**. Bu sonuç ikincil kaynakla teyit edildi; SGK'nın kendi aylık bülteni bu denetimde açılmadı.
- Etkisi: payda bir yıl sonu stoku, pay ise yıl boyu bir akım. Yıl içinde hızlı değişen illerde (2023 OHAL, 2023 EYT) yıl ortalaması ile Aralık değeri arasındaki fark oranları yanlı hale getirir.

**(c) "Zorunlu sigortalı" tanımı**
- 2016 dosyası stajyer ve kursiyerleri içeriyor, 2017+ içermiyor (R-01).
- Tanım (B11): "uzun vade sigorta kolları kapsamındaki bildirimler".
- 2023'te EYT ile emekli olanlar ve çalışmaya devam edenler (SGDP) bu tanımın dışında kalıyor olabilir (R-02). Mekanizma **doğrulanamadı**.

**(d) Yıl içinde ölen ile ölüm geliri**
- Bkz. §3.5 ve R-09.
- 2016 metaverisindeki "bir yıl içinde ölüm" penceresi ile 2018+ dipnotundaki "aynı yıl içinde" farklı tanımlar. Uygulamada farklı olup olmadıkları **doğrulanamadı**.

**(e) NACE Rev.2.1 (2025)**
- 41–43 toplamları Rev.2 tablosu (1.16) ile birebir aynı, yani `insaat_sigortali` etkilenmiyor (R-13).
- Ancak kod 45 kaldırıldı ve kod 95 dört kat büyüdü.
- B3 2025'te Tablo 3.1.1–3.1.3 Rev.2.1, Tablo 3.1.31 ise Rev.2 olarak etiketlenmiş.

**OHAL / deprem bölgesi:** Bkz. R-07.

---

## 6. Açık sorular

1. İş kazasında il ataması nasıl yapılıyor: kazanın olduğu il mi, işyerinin tescilli olduğu il mi, bildirimi alan il müdürlüğü mü? Bu soru SGK'ya yazılı olarak sorulmalı (R-01'deki Ankara revizyonu ve deprem bölgesindeki yerinden edilmiş işçiler açısından önemli).
2. EYT ile emekli olup aynı işyerinde çalışmaya devam edenler (SGDP) kaza payında yer alıp zorunlu sigortalı paydasından çıkıyor mu? Etkisi il bazında ne kadar?
3. 2018 şiddet kırılımındaki bozulmanın nedeni ne (kodlama mı, yazılım mı, rapor formu değişikliği mi)? SGK 2018 verisini revize etti mi? Revize bir kaynak bu denetimde aranmadı/bulunamadı (**doğrulanamadı**).
4. 2016 il bazında `insaat_sigortali` ve `isyeri` için revize (stajyersiz) bir kaynak var mı?
5. 2016→2017 doğu illerindeki sigortalı sıçramasının (R-08) idari bir nedeni var mı?
6. TÜİK yapı izni istatistiği AFAD/TOKİ afet konutlarını kapsıyor mu (R-14)?
7. 2023 deprem kaynaklı iş kazası ölümleri il bazında ayrıştırılabilir mi? SGK'dan il × materyal (20.03) ya da il × ay kırılımı istenebilir.
8. 2016 ve 2017 ölüm tanımı 2018+ ile aynı mı (R-09)?

---

## Kaynaklar (web, yalnızca okunan metindeki iddialar)

- Cumhurbaşkanı Kararı 6785 metni: https://www.alomaliye.com/2023/02/08/olaganustu-hal-ilan-edilmesi-hakkinda-cumhurbaskani-karari-karar-sayisi-6785/
- Elazığ Valiliği açıklaması (Elazığ OHAL kapsamında değil): https://haber.sol.org.tr/haber/valilik-elazig-ohal-ilan-edilen-iller-arasinda-bulunmuyor-366189 (arama özeti üzerinden; sayfa açılmadı)
- Aralık ayı 4/a zorunlu sigortalı tablosu (Kaynak: SGK): https://www.alomaliye.com/2024/11/29/sosyal-guvenlik-kapsaminda-calisan-sigortalilar-4-a-4-b-4-c-eylul-2024/amp/
- Sözcü, "Emekli sayısı arttı çalışanlar azaldı": https://www.sozcu.com.tr/emekli-sayisi-artti-calisanlar-azaldi-p27490
- Amasra maden patlaması (41–43 ölü): https://www.ntv.com.tr/turkiye/amasradaki-kazada-hayatini-kaybeden-43-madenci-anildi,02aMaRIsskGujaIp5lFbNQ ; https://www.evrensel.net/haber/472281/bartinda-maden-ocagindaki-grizu-patlamasinda-43-isci-yasamini-yitirdi (arama özeti üzerinden)
- Karesi patlayıcı fabrikası (11 ölü; 8 kadın, 3 erkek): https://www.ntv.com.tr/turkiye/son-dakikabalikesirde-patlayici-uretilen-fabrikada-patlama11-olu-7-yarali,6UhHwuAZTE-03w1vcjeUsw (arama özeti üzerinden)

"Arama özeti üzerinden" işaretli kaynakların sayfaları bu denetimde doğrudan açılmadı. Bilgiler arama motoru özetinden alındı ve tam metinle **doğrulanamadı**.
