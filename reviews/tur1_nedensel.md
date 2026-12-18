# Tur 1 — Nedensel tasarım denetimi (panel ve plan)

Denetleyen: bağımsız istatistik hakemi (nedensel çıkarım / panel ekonometrisi) · Tarih: 2026-12-18
Kapsam: `data/processed/panel_il_yil.csv` (810 × 55), `docs/veri_sozlugu.md`, `reports/veri_kalite_raporu.md`, `README.md`, `Desktop/deprem-isg-proje-plani.md`. Doğrulama için SGK 2019/2022/2023/2024/2025 yıllıklarındaki ham tablolardan (3.1.1, 3.1.2, 3.1.11, 3.1.13, 1.2, 1.10) salt okuma ile birkaç ulusal değer çekildi.
Kod ya da veri değiştirilmedi. Bütün sayılar bu panelden ya da adı verilen ham tablodan hesaplandı. Geçici betikler: `C:\Users\samic\AppData\Local\Temp\claude\s\787286598575\scratchpad\review_nedensel\a1.py … a7.py` (çıktılar `a*.txt`; geçici klasör, kalıcı değil).

Kısaltmalar: **Donör-60** = OHAL dışı 70 il eksi aşağıda tanımlanan 10 birinci halka komşu. **Ağır-4** = Hatay, Kahramanmaraş, Adıyaman, Malatya. **log-DiD** = log(OHAL hızı) − log(donör hızı) farkının referansa göre değişimi (iller havuzlanmış: Σsayı/Σpayda). **ES** = il ve yıl sabit etkili Poisson olay çalışması, il düzeyinde kümelenmiş SE.

---

## 0. Özet: en kritik 5 risk

1. **İş kazası (`kaza`) ve ciddi kaza (`kaza_g5p`) için ön dönemde paralel eğilim yok; etkinin işareti varsayıma göre değişiyor.** 2016–2022 arasında OHAL ile Donör-60 arasındaki log kaza hızı farkı −0,746'dan −0,471'e daralıyor (eğim +0,054/yıl). Bu, bildirimdeki yakınsamayla uyumlu. 2024–25 Poisson ES tahmini, eğilim yokken +0,176 (SE 0,044). OHAL'e doğrusal eğilim eklenince −0,102 (0,044) çıkıyor. `kaza_g5p` için aynı tahminler +0,183 ve −0,052. Bu iki sonuç değişkeni birincil olamaz.
2. **Ölüm hızındaki artışı sektör kompozisyonu neredeyse tümüyle açıklıyor.** İnşaatın sigortalı içindeki payı OHAL'de %12,5'ten %21,4'e, Ağır-4'te %12,3'ten %34,6'ya çıktı (2022→2025). Donör-60'ta değişim %9,8'den %11,0'a. Ulusal veride inşaatın ölüm hızı diğer sektörlerin 3,0–3,3 katı (2022: 23,3'e karşı 7,1 / 100 bin; 2024: 27,7'ye karşı 9,2). Payda olarak sigortalı alındığında 11 ilde 2024–25 ölüm etkisi +0,150 (0,079). Kompozisyona göre standardize edilmiş paydayla **+0,009 (0,064)**. Ağır-4'te +0,298'den −0,008'e iniyor. Doz değişkeni de kompozisyonla iç içe: Spearman(hasar, Δlog sigortalı) = 0,93; Spearman(hasar, Δinşaat payı) = 0,84. Tahmin edilmek istenen büyüklük (estimand) açıkça yazılmazsa "iş güvenliği bozuldu" yorumu bu veriyle savunulamaz.
3. **2023 yılı iki yönden kirli.** Bir yanda deprem anında iş başında ölenler var: ulusal Şubat 2023 ölümü 221, yılın diğer aylarının ortalaması 158,6, yani yaklaşık 62–74 fazla. OHAL'in 2023 fazla ölümü de donörlere göre ölçeklenince yaklaşık 66. Öte yanda bildirim kesintisi var: Ağır-4'te `kaza_g5p` 2022→2023'te Kahramanmaraş'ta −%23, Malatya'da −%21, Hatay'da −%12 düşerken donörlerde +%2,5 arttı. 2023 birincil son dönemden çıkarılırsa geriye 2024–2025 kalıyor. 11 il için en küçük saptanabilir etki (MDE) yaklaşık 0,17 log; Ağır-4 için yaklaşık 0,34 log. Güç sınırlı.
4. **Payda hem ölçüm hem kapsam bakımından sorunlu.** (a) Panelde payda "zorunlu sigortalı" (2022'de 17,33 M). Pay ise büyük olasılıkla çırak (0,64 M), stajyer/kursiyer (1,49 M) ve diğer sigortalılar (0,31 M) dahil tüm 4/1-a'yı kapsıyor (Tablo 1.2). Kapsam uyumsuzluğu ulusal düzeyde yaklaşık %14 ve zamanla değişiyor. (b) 2023'te ulusal zorunlu sigortalı −%5,3 düştü; 70 donör ilin 69'unda düşüş var (medyan −%6,2). (c) Sigortalı bir stok değişkeni (referans ayı doğrulanmadı). Hatay'da önce −%13, sonra +%38 oynayan bir stok 2023'teki yıl içi maruziyeti temsil etmez.
5. **SCM bu panelde teknik olarak uygun değil; il bazında çıkarım da yapılamıyor.** J = 60 donör, T0 = 7 ön dönem yılından çok büyük. Yalnız sonuç değişkeniyle kurulan SCM interpolasyona dönüyor: Adana, Adıyaman, Diyarbakır ve Hatay'da ön dönem RMSPE ≈ 0, ağırlık 30–40 küçük ile dağılıyor (Iğdır, Bayburt, Yalova, Gümüşhane gibi). Bu durumda RMSPE oranı istatistiği dejenere oluyor. Kilis (eğilimde 100. yüzdelik), Gaziantep ve Kahramanmaraş (97.) ile Şanlıurfa (seviyede 5,7. yüzdelik) donörlerin konveks zarfı dışında. Placebo-in-space'te il başına en küçük p = 1/61 = 0,016, 11 il için Bonferroni eşiği 0,0045. Yani tek bir ilin "anlamlı" çıkması matematiksel olarak imkânsız. Ek olarak Elazığ (ve kısmen Malatya) 24 Ocak 2020 Sivrice depremiyle **ön dönemde tedavi almış**: Elazığ'da 2020'de sigortalı +%38, inşaat sigortalısı 3,2 kat.

---

## 1. Bulgular tablosu

| ID | Önem | Sorun | Kanıt (hesap → değer) | Öneri |
|---|---|---|---|---|
| N01 | KRİTİK | `kaza` için farklı ön dönem eğilimi; işaret varsayıma bağlı | Havuzlanmış log hız farkı (OHAL − Donör-60) 2016…2022: −0,746, −0,718, −0,713, −0,660, −0,510, −0,481, −0,471 → eğim +0,054/yıl (2019–22: +0,060). ES (ref 2022): 2016 −0,296, 2019 −0,198, 2020 −0,043. 2024–25 statik etki +0,176 (0,044); OHAL doğrusal eğilimiyle −0,102 (0,044). Seviye sapması +0,18, eğilim dışdeğerlemesine göre sapma −0,085 ile −0,133 arası | `kaza` birincil olmaz; "bildirim tanısı" olarak raporlanır. Kullanılacaksa Rambachan–Roth (2023) türü duyarlılık (ön dönem ihlalinin büyüklüğüne göre güven kümesi) ve eğilimli ve eğilimsiz iki tahmin birlikte verilir |
| N02 | KRİTİK | Ölüm hızındaki artış kompozisyonla açıklanıyor; estimand tanımsız | Ulusal inşaat ölüm RR (inşaat / diğer, Tablo 3.1.2 + panel): 2019 4,75, 2022 3,31, 2024 3,01. RR = 3,2 ile kompozisyonun tek başına beklenen log-DiD katkısı: OHAL 2024 +0,123, 2025 +0,121; Ağır-4 +0,278 / +0,305. Gözlenen log-DiD (2024–25, 2016–22'ye göre): OHAL +0,175, Ağır-4 +0,339. Poisson ES (ön dönem 2017–2022), offset = sigortalı: 11 il +0,150 (0,079), Ağır-4 +0,298 (0,040). Offset = inşaat×3,2 + diğer: 11 il +0,009 (0,064), Ağır-4 −0,008 (0,046) | İki estimand ayrı ayrı ön-kayda alınır: (i) **toplam etki** (sigortalı başına ölüm; kompozisyon dahil), (ii) **sektör içi risk etkisi** (dolaylı standardizasyon; offset = Σ_s sigortalı_s × OHAL-dışı ulusal sektör hızı_s,t). Ulusal sektör hızları yıllığın 3.1.1/3.1.2 tablolarından her yıl için çıkarılmalı (en az inşaat/diğer; tercihen 5–8 sektör grubu) |
| N03 | KRİTİK | 2023: deprem anı ölümleri + bildirim kesintisi | Tablo 3.1.13: Şubat 2023'te 221 ölüm, Ocak 143, Mart 152, diğer 11 ay ort. 158,6 → fazla ≈ 62 (Ocak–Mart ortalamasına göre ≈ 74). Kadın ölümü Şubat'ta 8, diğer ayların ort. ≈ 4,6. OHAL 2023 ölüm 319; donör büyümesiyle ölçeklenmiş beklenen 253 → fazla ≈ 66. Hatay ile Kahramanmaraş 2023'te 118 ölüm (2022'de 41). `kaza_g5p` 2022→23: K.Maraş 1042→802, Malatya 1018→806, Hatay 1427→1262, Osmaniye 780→686; donörlerde +%2,5. `sig_ik` 2023 ES −0,193 (0,083) | 2023 birincil son dönemden çıkarılır, ayrı "akut faz" katsayısı olarak raporlanır. Birincil son dönem 2024–2025. 2023 OHAL fazlası ile Şubat ulusal fazlasının örtüşmesi raporda üçgenleme olarak verilir. İl × ay ölüm verisi için SGK'ya bilgi edinme başvurusu (Tablo 3.1.13'ün il kırılımı) ya da İSİG aylık il raporları |
| N04 | YÜKSEK | Pay ile payda arasında kapsam uyumsuzluğu | Tablo 1.2 (2025 yıllığı): 2022 aktif 4/1-a 19,81 M; zorunlu 17,33 M (= panel `sigortali`); çırak 0,64 M; stajyer/kursiyer 1,49 M (2016: 0,36 M → 2017: 1,14 M sıçrama); diğer 0,31 M. Kaza tablolarının başlığı "4-1/a kapsamındaki sigortalılar" diyor; çırak ve stajyerlerin paya girip girmediği **doğrulanmadı** | Payın kapsamı SGK metaverisinden ya da yazılı başvuruyla doğrulanır. Tablo 1.7'den il × sigortalılık türü (aktif 4/1-a) çekilip alternatif payda olarak kullanılır. Mesleki eğitim öğrencileri il dağılımı bakımından OHAL'de farklıysa yanlılık yaratır |
| N05 | YÜKSEK | 2023 ulusal sigortalı düşüşü ve stok/akış sorunu | Panelde ulusal zorunlu sigortalı 2022→23: 17,33 M → 16,41 M (−%5,3). Donörlerde Δlog medyanı −0,062, 69/70 ilde düşüş. Aynı yıl yaşlılık aylığı alan sayısı 6,28 M → 8,09 M (EYT dönemiyle eş zamanlı; nedensellik doğrulanmadı). Hatay sigortalı 2022→23→25: 208 bin → 181 bin → 286 bin. Tablo 1.10/1.11'in referans ayı (Aralık mı, yıllık ortalama mı) metaveride bulunamadı | Payda olarak yıllık ortalama maruziyet kullanılır: SGK aylık il istatistiklerinden 12 ay ortalaması. Bu yapılamıyorsa Poisson modelinde log(sigortalı) offset yerine kontrol değişkeni olur (katsayı 1'e zorlanmaz) ve offset'siz sayım modeli ile nüfus offset'li model birlikte raporlanır |
| N06 | YÜKSEK | Payda kayması tahmini belirgin biçimde değiştiriyor | ES 2024 ve 2025: offset sigortalı +0,051 / +0,053; offset yok +0,135 / +0,165; offset nüfus +0,151 / +0,180. OHAL sigortalı log-DiD (ref 2022): 2023 +0,022, 2024 +0,095, 2025 +0,120; nüfus 2023 −0,019. Sayımdaki artışın büyük kısmı istihdam artışından geliyor. Demeaned SCM'de kaza/nüfus için 11 il ortalama açığı 0,295, kaza/sigortalı için 0,144 | Ana model: sayım + offset(log sigortalı) (toplam hız). Raporda "sayım etkisi = hız etkisi + maruziyet etkisi" ayrıştırması tablo olarak verilir. Nüfus paydası yalnız sağlamlık içindir (kayıtlı istihdam yoğunluğu illere göre 0,04–0,30 arasında değişiyor) |
| N07 | YÜKSEK | Tedavi homojen değil; 11 il üç belirgin katmana ayrılıyor | `hasar_agir_1000`: Hatay 127,7; Adıyaman 88,6; Malatya 88,0; K.Maraş 84,4 → **doğal kırılım** → Osmaniye 28,8; Elazığ 17,2; Kilis 17,0; Gaziantep 13,5 → Diyarbakır 4,8; Şanlıurfa 2,8; Adana 1,3. Spearman(hasar, kura) = 0,96. Ölüm log-DiD (2024–25, 2016–22'ye göre): Ağır-4 +0,339, Orta-4 +0,127, Hafif-3 +0,023 | Birincil tedavi: 11 il, ikili (politika tanımı, önceden sabit). Önceden kayda alınan birincil heterojenlik: Ağır-4 / Orta-4 / Hafif-3 katmanları. Sürekli doz (`kura_konut_1000`) yalnız keşifsel analizde; N02 nedeniyle doz, kompozisyon kanalından ayrıştırılamaz |
| N08 | YÜKSEK | Elazığ (ve Malatya) ön dönemde tedavi görmüş | Elazığ sigortalı 2019→2020: 66.764 → 91.960 (+%38); inşaat sigortalısı 9.538 → 30.875 (3,2×); Elazığ'ın kaza hızı 2020'de payda şişmesiyle düştü (1.366 → 1.311). Malatya 2020'de sigortalı +%12, inşaat +%52. Demeaned SCM'de Elazığ ön dönem RMSPE yüzdeliği 78 | Sağlamlıkta Elazığ ve Malatya çıkarılır ya da 2020–2021 için il×yıl göstergesi eklenir. Elazığ 2020 ayrıca mekanizmanın küçük ölçekli bir "ön replikasyonu" olarak ayrı vaka analizi yapılabilir |
| N09 | YÜKSEK | SCM interpolasyonu, aşırı uyum ve konveks zarf dışında kalan birimler | Yalnız sonuç değişkeniyle kurulan SCM (log kaza/sigortalı, 2016–22, Donör-60): Adana, Adıyaman, Diyarbakır, Hatay için ön dönem RMSPE ≈ 0,000 (demeaned), 28–40 donör > 0,01 ağırlık alıyor. Placebo ön dönem RMSPE medyanı 0,001 → RMSPE oranı 10^11 mertebesine çıkıyor. Kilis ön dönem RMSPE 0,29–0,31 (donörlerin 93–97. yüzdeliği). Ön dönem eğilim yüzdeliği: Kilis 100, Gaziantep 97, K.Maraş 97, Malatya 93, Şanlıurfa 93; Şanlıurfa seviye yüzdeliği 5,7 | Ana tahminci SCM olmamalı. SDID (ridge düzenlemeli birim ağırlıkları + zaman ağırlıkları; Arkhangelsky vd. 2021) ya da Poisson FE ES kullanılır. SCM yalnız tamamlayıcı olarak ve şu koşullarla: kısıtlı donör (ör. 2022 sigortalısı ≥ 50 bin; şu an 60 donörün 19'u bunun altında), ortalaması alınmış (demeaned) ya da augmented SCM (Ben-Michael vd. 2021), Kilis il bazlı SCM'den çıkarılır |
| N10 | YÜKSEK | Küçük sayılar: ölüm il bazında gürültülü | Ön dönem yıllık ölüm ortalaması: Kilis 1,6; Adıyaman 6,0; Osmaniye 6,1; Malatya 11,1; Şanlıurfa 12,0. Donörlerin 17/70'inde ortalama < 5. Aşırı yayılım (sd²/ort, ort ≥ 5 donörler) medyanı 1,27. Log (ölüm+0,5) SCM'de 11 il ortalama açığı 0,111, plasebo p = 0,27; aynı veriyle havuzlanmış Poisson ES'de permütasyon p = 0,010 | Ölüm için il bazlı SCM yapılmaz. Havuzlanmış Poisson FE (11 il ya da katman) + randomizasyon çıkarımı kullanılır. İl bazında yalnız betimsel sonuç ve küçültülmüş (shrinkage, ör. hiyerarşik Poisson–gamma) tahmin verilir |
| N11 | ORTA | Yayılma (spillover): komşularda 2023–24'te kaza artışı var, kanıt karışık | Birinci halka komşular (GeoJSON bitişikliği + K.Maraş–Kayseri, Diyarbakır–Muş): Batman, Bingöl, Erzincan, Kayseri, Mardin, Mersin, Muş, Niğde, Sivas, Tunceli. Komşu − Diğer log hız DiD (ref 2022): 2023 +0,133, 2024 +0,136, 2025 −0,054. Mersin +0,49, Sivas +0,53 (2023). Komşuların ön dönem farkı da yükseliyor (2018 −0,194 → 2022 0). Ölüm hızı DiD negatif (2023 −0,18, 2025 −0,35). Komşuların sigortalı DiD'i yalnız +%1,4 / +%1,9 | 10 komşu ana donör havuzundan çıkarılır (Donör-60). Komşular ayrıca kendi başına "yayılma grubu" olarak raporlanır (AS4). Duyarlılık: komşular dahil (70) ve ikinci halka da çıkarılmış hâli |
| N12 | ORTA | Göç alan iller: veri, göçe göre donör dışlamayı desteklemiyor | 2023 net göç hızı en yüksek donörler: Gümüşhane 71,9‰, Çankırı 59,6, Tunceli 52,5, Sinop 41,7, Kırıkkale 36,6, Yalova 34,8, Kastamonu 33,1, Giresun 27,9, Niğde 27,1, Sivas 25,6. Donörlerde 2023 göçü ile Δlog kaza hızı (2022→23) korelasyonu: Pearson −0,003, Spearman −0,040; Δlog sigortalı ile 0,145 / 0,246. Bu iller 2024'te negatif net göçe dönüyor (geri dönüş) | Göç gerekçesiyle ana havuzdan dışlama yapılmaz. Sağlamlıkta 2023 net göçü en yüksek 10 il çıkarılır. Bu iller SCM'de yüksek ağırlık alıyorsa (Yalova, Gümüşhane ve Çankırı alıyor) ağırlık sınırı konur |
| N13 | ORTA | 2023 ulusal ölüm kırılması ortak şok; büyük ölçüde OHAL'e özgü değil | OHAL dışı 70 ilde ölüm 2022→23: +329 (1.318 → 1.647); 70 ilin 44'ünde artış. En büyük 10 il artışın %79'u: İstanbul +97, Ankara +49, Konya +25. İstanbul hariç oran 1,216. Kalıcı: İstanbul 245 → 342 → 317 → 315, Ankara 99 → 148 → 146 → 161. Göçle ilişkisiz (göç–Δhız korelasyonu ≈ 0). Ulusal aylık ölüm 2022'nin ikinci yarısında ort. 136, 2023'ün Şubat dışı ayları ort. 158,6, 2024 ort. 158 | Yıl sabit etkileri bu ortak şoku çarpımsal olarak soğurur. Asıl risk, şokun sektör bileşimiyle etkileşmesi: ulusal inşaat ölümü 2022'de 422, 2024'te 552. N02'deki standardizasyon bunu da düzeltir. "Bölgeden çıkan işçinin başka ilde kaza geçirmesi" hipotezi için 2023 donör sıçramasının kalıcı olması ve göçle ilişkisizliği aleyhte kanıt. Yine de SGK'nın kazayı işyeri sicilinin iline mi kazanın olduğu ile mi atadığı doğrulanmalı |
| N14 | ORTA | `kaza_g5p`'de 2018 kırılması ve süregiden kayma | Ulusal 5+ gün payı: 2016 %35,1, 2017 %32,9, **2018 %13,2**, 2019 %26,7, … 2025 %22,0. "Kaza günü çalışır" payı 2018'de %80,6, sonra %51'den %61'e tırmanıyor. 2018 / ort(2017, 2019) oranı: OHAL medyanı 0,50, diğer illerin medyanı 0,46 (dağılım 0,27–3,45) | `kaza_g5p` analizinde 2018 ön dönemden çıkarılır. Yükselen "çalışır" payı, büyümenin hafif kazaların bildiriminden geldiğini gösteriyor; bu yüzden `kaza` yerine `kaza_g5p` tercih edilir, ama N01'deki eğilim sorunu `g5p`'de de var (eğim +0,044/yıl) |
| N15 | ORTA | `sig_ik` uygun sonuç değişkeni değil | Tanımı: "yıl içinde bağlanan, kaza yılı fark etmeksizin" → gecikmeli ve idari. 2023 ES −0,193 (0,083), yani idari kesintiyle uyumlu düşüş; 2024 +0,013 | Sonuç değişkeni olarak çıkarılır. Yalnız 2027 ve sonrası veriyle `sig_ik_ayniyil` ya da kaza yılına göre izleme mümkünse eklenir |
| N16 | ORTA | 2016 yılının karşılaştırılabilirliği | Ölüm ES 2016 −0,184 (0,142), nüfus offset'iyle −0,280. 2017–2021 katsayıları ±0,035 içinde. 2016 yıllığı farklı formatta (tek "Bölüm 3"). Adana 2016 sigortalısı Tablo 1.11'de 296.955, 2023 yıllığı Tablo 1.10'da 291.988 (geriye dönük revizyon) | Birincil ön dönem 2017–2022 (6 yıl). 2016 dahil hâli sağlamlık olarak verilir. İl sigortalısı serisi tek kaynaktan (2025 yıllığı Tablo 1.10, 2016–2025) yeniden çekilip Tablo 1.11 ile karşılaştırılır |
| N17 | ORTA | Çıkarım: az sayıda tedavi kümesi, p-değeri çözünürlüğü, çoklu test | Kümelenmiş SE (81 küme, 11 tedavi; Ağır-4'te 4 tedavi kümesi) aşağı yanlı: Ağır-4 ölüm SE'si 0,040 iken 11 ilde 0,079, yani gerçekçi değil. Permütasyon (400 çekiliş, 60 donörden rastgele 11): ölüm/sigortalı için plasebo sd 0,062, p = 0,010; kaza için plasebo %2,5–97,5 aralığı (−0,100, +0,203), dağılım sağa kaymış (eğilim heterojenliği). Placebo-in-space, il başına en küçük p = 1/61 | Birincil çıkarım: havuzlanmış etki için randomizasyon (permütasyon) çıkarımı. Tam C(60,11) uzayından ≥ 10.000 çekiliş ile çözünürlük sorun olmaz. Destekleyici olarak Conley–Taber (2011) türü kalıntı tabanlı aralık ya da kısıtlı wild cluster bootstrap. İl bazında yalnız sıralama ve betimleme. Çoklu sonuçlar için bkz. §5 |
| N18 | ORTA | Ön dönem kısa ve iki ortak şok içeriyor | 2018–19 döviz krizi: ulusal inşaat sigortalısı 2,08 M (2017) → 1,29 M (2019), −%38. 2020 COVID: ulusal kaza 422 bin → 384 bin. Bu şoklar OHAL ile donörlerde farklı büyüklükte (OHAL inşaat log-DiD 2019 −0,189, 2020 −0,014) | Yıl sabit etkileri ortak kısmı soğurur. İnşaat payı ön dönem eşleştiricisi olarak (SDID/SCM) ve kontrol olarak (Poisson) girer. COVID yılını çıkararak sağlamlık yapılır |
| N19 | DÜŞÜK | Donörde tekil felaket aykırıları | Bartın 2022'de 48 ölüm (önceki yıllar 2–7; Amasra maden kazası dönemi). Zonguldak, Manisa (madencilik). İzmir 30.10.2020 depremi (verilerde belirgin kırılma görülmedi) | Ölüm analizinde Bartın 2022 için il×yıl göstergesi ya da Bartın çıkarılarak sağlamlık. Madencilik payı eşleştirici olarak eklenir (N20) |
| N20 | DÜŞÜK | Eksik açıklayıcılar | Panelde yalnız inşaat payı var. Ölüm riski sektörler arasında çok farklı (inşaat RR ≈ 3; madencilik de yüksek olmalı, panelden hesaplanmadı) | Bkz. §6: Tablo 1.11'den 5–8 sektör payı, ulusal sektör hızları, işyeri büyüklüğü (Tablo 1.15), aylık il sigortalısı, geçici koruma altındaki Suriyeli oranı |
| N21 | DÜŞÜK | OHAL ölüm toplamı 2023–2025'te üç yıl üst üste 319 | İl dağılımları farklı (2023: K.Maraş 61, Hatay 57; 2024: Gaziantep 65, Hatay 50; 2025: Hatay 73, Gaziantep 48). Ulusal toplamlar da farklı (1.966 / 1.897 / 1.931) | Ayrıştırma hatası işareti yok; tesadüf. Altın değer testine bir satır eklenmesi yeterli |
| N22 | DÜŞÜK | Bütünlük: sonuç verisi zaten görüldü | Kalite raporu §5, OHAL ve diğer illerin son dönem hızlarını gösteriyor; bu denetim de etki büyüklükleri hesapladı | Ön-analiz planı "veriye erişimden sonra kaydedilmiş" diye dürüstçe beyan edilir; görülen analizler listelenir (§5) |

---

## 2. Konu bazında gerekçeler

### 2.1 Tedavi tanımı (madde 1)
Hasar dağılımı belirgin üç katmana ayrılıyor. Ağır-4'te ağır hasarlı konut 1000 kişi başına 84–128, kura konutu 58–93. Ardından 29'a sert bir düşüş geliyor (Osmaniye). Hafif-3'te (Adana, Şanlıurfa, Diyarbakır) değer 1,3–4,8. Bu iller fiziksel olarak hemen hemen "tedavi görmemiş", ama OHAL'in idari ve ekonomik etkilerine maruz kalmışlar. İkili 11 il tanımı etkiyi Hafif-3 ile sulandırıyor: ölüm log-DiD'i Hafif-3'te +0,023, Ağır-4'te +0,339.

**Öneri:** Araştırma sorusu ve ön-kayıt açısından birincil tedavi 11 OHAL ili, ikili. Politikayla tanımlı ve önceden sabit olduğu için araştırmacı serbestliği yok. Ağır-4 / Orta-4 / Hafif-3 katmanları önceden kayda alınan birincil heterojenlik analizi. Sürekli doz için yöntem Callaway, Goodman-Bacon & Sant'Anna (sürekli tedavili DiD) olabilir, ama 11 gözlemle yalnız betimsel kalır. Asıl engel şu: hasar, sigortalı değişimiyle 0,93 ve inşaat payı değişimiyle 0,84 sıra korelasyonuna sahip. Bu yüzden doz-yanıt eğimi "daha çok inşaat işçisi" ile "daha tehlikeli inşaat" arasında ayrım yapamaz (N02).

### 2.2 Donör havuzu ve yayılma (madde 2)
GeoJSON bitişikliğinden birinci halka komşu 10 il: Batman, Bingöl, Erzincan, Kayseri, Mardin, Mersin, Muş, Niğde, Sivas, Tunceli. Kahramanmaraş–Kayseri ve Diyarbakır–Muş sınırları köşe yuvarlaması yüzünden kaçmıştı, elle eklendi. Komşularda 2023–24'te kaza hızı Diğer'e göre +0,13 log yükseliyor, 2025'te kayboluyor. Bu desen geçici bir yayılmayla uyumlu: bölgeden taşınan firmalar ya da üs olarak kullanılan iller. Ama komşuların ön dönem eğilimi de yükseliyor. Ölümde ters yönde (−) bir fark var. İhtiyat gereği ana havuzdan çıkarılmalı. 60 donör güç için yeterli.

Göç alan iller (Gümüşhane, Çankırı, Tunceli, Sinop, Kırıkkale, Yalova, Kastamonu…) küçük iller. Göçün bir kısmı muhtemelen geçici barınma, 2024'te tersine dönüyor. Göç, kaza hızı değişimiyle ilişkisiz (r ≈ 0). Bu illerin dışlanması yalnız sağlamlık olarak yapılmalı. Asıl tehlike, SCM'nin bu küçük illere yüksek ağırlık vermesi: demeaned SCM'de Yalova Gaziantep için 0,62, Kahramanmaraş için 0,43 ağırlık alıyor.

### 2.3 Paydalar (madde 3)
Oran paydası kayınca yanlılığın yönü dönemden döneme değişiyor:
- **2023, ağır iller:** Sigortalı stoğu düştü (Hatay −%13, Malatya −%12, K.Maraş −%11), kaza sayısı da düştü. Stok yıl sonu değeriyse, Ocak ayının depremden önceki tam maruziyeti eksik sayılır ve hız yukarı yanlı olur. Bildirim kesintisi ise payı aşağı çeker. Net yön belirsiz.
- **2024–25:** Sigortalı OHAL'de donörlere göre +%9,5 / +%12 arttı. Ağır-4'te 2024–25 ortalamasının 2022'ye göre ham log değişimi 0,11–0,28 (K.Maraş 0,11, Malatya 0,13, Hatay 0,25, Adıyaman 0,28). Gelen işçiler kayıtlıysa hız doğru ölçülür. Paya yansıyan ama paydaya yansımayan kayıt dışı işçiler varsa hız yukarı, kayıt dışı işçilerin kazası hiç bildirilmiyorsa aşağı yanlı olur.
- **Kompozisyon (N02):** Payda doğru bile olsa toplam hız, sektör karışımı yüzünden yükselir.

| Seçenek | Ne ölçer | Bu panelde sonuç (kaza, ES 2024 / 2025) | Değerlendirme |
|---|---|---|---|
| `kaza_100k` (sigortalı) | Kayıtlı işçi başına risk | +0,051 / +0,053 | Kavramsal olarak doğru payda; ölçüm sorunları N04–N05 |
| `kaza_100k_nufus` | Nüfus başına yük | +0,151 / +0,180 | İstihdam artışını etkiye katıyor; yalnız sağlamlık |
| Sayım, offset yok | Toplam kaza yükü | +0,135 / +0,165 | Politika yükü (ek kaza sayısı) için yararlı; risk değil |
| Sayım + offset log(sigortalı), Poisson FE | = hız, sayım gürültüsünü doğru ağırlıklandırır | yukarıdaki ilk satırla aynı | **Ana model** |
| Sayım + offset log(E_std) (dolaylı standardizasyon) | Sektör içi risk | ölüm: +0,009 (0,064) | **Anahtar ikincil estimand** |
| Sayım + log(sigortalı) kontrol (offset değil) | Esneklik serbest | — | Payda hatasına sağlam; sağlamlık |

### 2.4 Sonuç değişkeni (madde 4)
- `kaza`: Ulusal artış 2,7 kat. Büyümenin büyük kısmı hafif kazalardan geliyor ("çalışır" payı %51 → %61). OHAL'in hızı 2016–22'de 2,13 kat, donörlerinki 1,62 kat arttı (bildirimde yakınsama). Eğilim sorunu nedeniyle birincil olamaz (N01).
- `kaza_g5p`: Bildirim davranışına daha az duyarlı (ESAW ciddi kaza tanımına yakın), ama 2018 kırılması (N14) ve eğilim (+0,044/yıl) var. İkincil.
- `olum`: Ön dönem ES 2017–2021 arasında −0,02 ile +0,03, yani paralel eğilim en iyi bu değişkende. Kayıtlı ölümü gizlemek zor. Sayılar küçük, ama havuzlanınca OHAL'de yılda ≈ 178 ölüm var. **Birincil**, havuzlanmış Poisson ile.
- `sig_ik`: Çıkarılmalı (N15).
- Küçük sayılar için il bazlı SCM yerine havuzlanmış Poisson FE ES ve katman bazında havuzlama yapılmalı. İl bazında hiyerarşik shrinkage önerilir (N10).

### 2.5 Ön dönem uyumu (madde 5)
Ön dönem 7 yıl (önerilen 6 yıl: 2017–22). Kaza ve `g5p` için ihlal net; ölüm için kabul edilebilir. Ön dönem testleri düşük güçlüdür ve testten sonra yapılan seçim yanlılık doğurur (Roth 2022). Bu yüzden kaza/`g5p` için "eğilimli ve eğilimsiz" iki tahmin ile ön dönem ihlalinin büyüklüğüne göre duyarlılık (Rambachan–Roth) önerilir. Uyum zayıf illerde (Kilis, Şanlıurfa, Gaziantep, K.Maraş) augmented SCM ya da demeaned SCM kullanılır; Kilis il bazlı analizden çıkarılır. Elazığ 2020 için N08 geçerli.

### 2.6 2023 ulusal kırılma (madde 6)
Donörlerde ölüm hızı 8,1'den 11,0'a çıkıyor (Donör-60). Artış 44/70 ilde görülüyor, kalıcı (2024: 10,5; 2025: 10,7) ve göçle ilişkisiz. Ulusal aylık seride artış 2022'nin ikinci yarısında başlamış (ort. 136/ay), 2023'te Şubat dışı aylarda 158,6. Bu desen, deprem kaynaklı bir yer değiştirme etkisinden çok ulusal bir düzey kaymasını (kayıt, kapsam ya da gerçek) gösteriyor. Yıl sabit etkileri bunu çarpımsal olarak soğurur. Kalan risk şokun sektörle etkileşmesi; dolaylı standardizasyon bunu düzeltir. "Bölgeden çıkan işçi başka ilde kaza geçirdi" etkileşimi için veride destek bulunamadı. İstanbul'daki +97 ölümün bir kısmının deprem bölgesinde çalışıp İstanbul sicilli işyerine yazılmış olması ihtimali dışlanamaz; İstanbul 2024'te 317'de kaldı, yani etki büyük ölçüde kalıcı. SGK'nın il atama kuralı doğrulanmalı.

### 2.7 Deprem anı ölümleri (madde 7)
Ulusal Şubat fazlası (≈ 62–74) ile OHAL'in 2023 fazlası (≈ 66) neredeyse aynı büyüklükte. Bu, OHAL'in 2023 ölüm artışının tamamının deprem anına ait olabileceğini gösteriyor. İkinci deprem 13:24'te, mesai saatinde oldu (Elbistan); bu, iş başında ölümü makul kılıyor. Tasarım önerileri:
1. Birincil son dönem 2024–2025; 2023 ayrı katsayı.
2. 2023 için "Şubat fazlası düşülmüş" alternatif seri: OHAL 2023 ölümünden ulusal Şubat fazlası çıkarılır (≈ 66 → düzeltilmiş ≈ 253). Bu yalnız duyarlılık analizi, çünkü fazlanın tamamının OHAL'de olduğu varsayılıyor.
3. Şubat fazlası 3.1.13'te cinsiyete göre de görülüyor (kadın 8'e karşı ≈ 4,6). Erkek/kadın ayrımı ve İSİG aylık il raporları ile üçgenleme.
4. SGK'ya il × ay ölüm tablosu için bilgi edinme başvurusu. Bu, deprem anı ölümlerini doğrudan ayırır ve gerçekten gerekli.

### 2.8 Çıkarım (madde 8)
- **Placebo-in-space:** İl başına p ≥ 1/61 ≈ 0,016. 11 il için Bonferroni ya da Holm eşiğinde (0,0045) il bazında hiçbir sonuç anlamlı olamaz. İl bazlı p'ler yalnız betimsel verilmeli.
- **Havuzlanmış etki:** 60 donörden rastgele 11 il seçimiyle permütasyon dağılımı (C(60,11) ≈ 3,4×10^11; 10.000 çekiliş yeterli). Bu denetimdeki 400 çekilişte ölüm/sigortalı için p = 0,010 bulundu. Seviye-bazlı statik model olduğu için yorumlanmamalı. Ön-kayıtlı modelle yeniden hesaplanmalı.
- **RMSPE oranı:** J ≫ T0 olduğu için dejenere (N09). Kullanılacaksa ön dönem RMSPE'si donör medyanının 2 katından büyük plasebolar dışlanmalı (Abadie vd. 2010'daki uygulama) ve düzenlemeli SCM kullanılmalı.
- **Kümelenmiş SE:** 11 (ya da 4) tedavi kümesiyle aşağı yanlı. Yalnız destekleyici olarak kullanılır.
- **Çoklu karşılaştırma:** Tek birincil hipotez. İkinciller Holm ile aile içinde düzeltilir. Keşifsel olanlar açıkça etiketlenir.

---

## 3. Önerilen ana spesifikasyon

| Bileşen | Seçim | Gerekçe |
|---|---|---|
| **Birincil sonuç** | `olum` (iş kazası sonucu ölen 4/1-a sigortalı sayısı) | Ön dönem paralelliği en iyi (ES 2017–21: −0,02…+0,03); bildirim davranışına en az duyarlı |
| İkincil sonuçlar | `kaza_g5p` (2018 hariç), `kaza` (bildirim tanısı), `olum_kaza_1000` (ağırlık) | N01, N14 |
| **Payda / offset** | Poisson'da offset log(sigortalı) → **toplam etki**. Anahtar ikincil: offset log(E_std), E_std = Σ_s sigortalı_{s,i,t} × r_{s,t}^{OHAL-dışı} → **sektör içi risk etkisi** | N02, N06 |
| **Tedavi** | 11 OHAL ili × 1{yıl ∈ 2024–25}; 2023 ayrı katsayı | N03, N07 |
| Heterojenlik | Ağır-4 / Orta-4 / Hafif-3 katman etkileşimleri (önceden kayıtlı) | N07 |
| **Donör havuzu** | Donör-60 (70 − 10 birinci halka komşu) | N11 |
| **Ön dönem** | 2017–2022 (6 yıl); `g5p`'de 2018 hariç | N14, N16 |
| **Son dönem** | 2024–2025 (birincil); 2023 akut faz (raporlanır, yorumlanmaz) | N03 |
| **Tahminci** | Poisson FE (il + yıl) olay çalışması; birincil katsayı = 2024–25 ortalama etkisi (2017–22 ortalamasına göre, log ölçek; etki = e^β − 1) | Sayım verisine uygun; sıfırlarla çalışır; Wooldridge (1999) Poisson FE tutarlılığı |
| Tamamlayıcı tahminci | Log hız üzerinde SDID (havuzlanmış OHAL serisi + Ağır-4); SCM yalnız betimsel (kısıtlı donör, demeaned, Kilis hariç) | N09 |
| **Çıkarım** | Randomizasyon çıkarımı (60 donörden 11'li 10.000 rastgele atama, iki yönlü p); destekleyici: il-kümeli SE ve Conley–Taber aralığı; katmanlar için C(60,4) tam permütasyon | N17 |
| Güç | 11 il, ölüm, 2 son dönem yılı: SE ≈ 0,06 → MDE (α = 0,05, güç %80) ≈ 0,17 log (≈ %19). Ağır-4: SE ≈ 0,12 → MDE ≈ 0,34 log | Permütasyon sd'si (0,062) ile uyumlu |

---

## 4. Önerilen sağlamlık analizleri (öncelik sırasıyla)

1. **Kompozisyon standardizasyonu:** RR = 2,5 / 3,2 / 4,0 ve yıl-özgü ulusal sektör hızlarıyla E_std. Mümkünse 5–8 sektör grubu (madencilik dahil).
2. **2023 muamelesi:** (a) 2023 hariç (ana model), (b) 2023 dahil, (c) 2023'te Şubat ulusal fazlası düşülmüş.
3. **Payda:** sigortalı / aktif 4/1-a (Tablo 1.7) / nüfus / offset'siz + log(sigortalı) kontrolü / mümkünse aylık ortalama sigortalı.
4. **Ön dönem eğilimi:** kaza ve `g5p` için OHAL doğrusal eğilimli model ve ön dönem ihlali büyüklüğüne göre Rambachan–Roth duyarlılığı.
5. **Donör havuzu:** 70 (komşular dahil); 60 − göçte ilk 10; 60 − ikinci halka; 2022 sigortalısı ≥ 50 bin olan donörler; İstanbul hariç; Bartın hariç (ölüm).
6. **Tedavi kümesi:** Elazığ ve Malatya hariç (2020 depremi); Kilis hariç; Ağır-4 tek başına; Hafif-3 "plasebo benzeri" katman olarak.
7. **Ön dönem:** 2016 dahil; 2020 hariç.
8. **Tahminci üçgenlemesi:** SDID, augmented SCM, demeaned SCM, Poisson ES. Tutarlılık tablosu ön-kayıtta belirtilen yön/işaret ölçütüyle değerlendirilir.
9. **Leave-one-out:** her tedavi ilini ve en yüksek ağırlıklı 5 donörü sırayla çıkarma.
10. **Placebo-in-time:** sahte tedavi 2020 değil **2021** (2020 hem COVID hem Elazığ). Ön dönem 2017–2020 ile.
11. **Yayılma grubu:** komşu 10 il ayrı tedavi grubu olarak (AS4).
12. **ML karşı-olgusal** (LightGBM/GP): yalnız ek; 6 yıllık ön dönemle aşırı uyum riski yüksek. Zaman bloklu çapraz doğrulama ile ve yalnız donörlerde eğitilir.

---

## 5. Ön-analiz planı taslağı (1 sayfa)

**Başlık:** 6 Şubat 2023 depremleri sonrası OHAL illerinde iş kazası ölüm hızı: Poisson FE olay çalışması ve randomizasyon çıkarımı.
**Kayıt yeri / zamanı:** OSF, analiz kodu çalıştırılmadan önce. **Beyan:** Panel kuruldu, betimsel OHAL / diğer tabloları görüldü, bağımsız denetimde ön tahminler hesaplandı (bu rapor). Plan bu bilgiyle yazılmıştır; sonuçları görülmüş analizler aşağıda "doğrulayıcı" değil "ön bilgi" olarak işaretlidir.

**H1 (birincil, tek):** 2024–2025'te 11 OHAL ilinde sigortalı başına iş kazası ölüm hızı, Donör-60'tan inşa edilen karşı-olgusala göre yüksektir (iki yönlü test).
**H2 (anahtar ikincil):** Sektör bileşimi standardize edildiğinde (E_std offset) etki sıfırdan farklıdır. H1 + / H2 0 ise yorum "kompozisyon kanalı"; H1 + / H2 + ise "sektör içi risk artışı".
**H3 (heterojenlik):** Etki Ağır-4'te Hafif-3'ten büyüktür (katman etkileşimi, tek yönlü).
**İkincil aile (Holm):** `kaza_g5p` hızı, `kaza` hızı, `olum_kaza_1000`, toplam ölüm sayısı (offset'siz).
**Keşifsel:** sürekli doz (`kura_konut_1000`), il bazlı etkiler, 2023 akut faz, yayılma grubu, ML karşı-olgusal.

**Veri:** `panel_il_yil.csv` (sürüm hash'i kayda girer). İl × yıl, 2017–2025. Sonuç: `olum`. Maruziyet: `sigortali`. E_std için ulusal sektör hızları yıllık 3.1.1/3.1.2'den, sektör payları Tablo 1.11'den çekilir.
**Örneklem:** 11 tedavi + 60 donör. Dışlananlar: Batman, Bingöl, Erzincan, Kayseri, Mardin, Mersin, Muş, Niğde, Sivas, Tunceli.
**Model:** log E[olum_it] = log(sigortalı_it) + α_i + λ_t + Σ_{k≠2022} β_k·OHAL_i·1{t=k}. Birincil parametre: θ = ort(β_2024, β_2025) − ort(β_2017…β_2021); etki = e^θ − 1.
**Çıkarım:** 10.000 rastgele 11'li donör ataması (tohum = 20230206), iki yönlü p = Pr(|θ_plasebo| ≥ |θ|). α = 0,05. Destekleyici: il-kümeli SE, Conley–Taber aralığı.
**Ön dönem kontrolü:** β_2017…β_2021 raporlanır. Ortak F testi yalnız betimseldir; seçim kriteri değildir.
**Çoklu test:** H1 düzeltmesiz; H2–H3 ve ikincil aile Holm ile.
**Güç beyanı:** MDE ≈ %19 (11 il), ≈ %40 (Ağır-4). Anlamsız sonuç "etki yok" diye değil, güven aralığıyla raporlanır.
**Sapma kuralları:** Veri revizyonu, payda kapsamı doğrulaması (N04) ya da SGK il atama kuralı (N13) planı değiştirirse değişiklik tarihli ek olarak kaydedilir ve ilk plan sonuçları da raporlanır.
**Raporlanacak:** Olay çalışması grafiği, θ ve %95 randomizasyon aralığı, H2 karşılaştırması, katman tablosu, §4'teki sağlamlık listesinin ilk 6 maddesi, yöntemler arası tutarlılık tablosu.

---

## 6. Panelde eksik değişkenler (yalnız gerekli olanlar)

| Değişken | Neden gerekli | Kaynak / maliyet |
|---|---|---|
| **Ulusal sektör kaza ve ölüm sayıları, yıl bazında** (en az inşaat 41–43 / diğer; tercihen madencilik 05–09, imalat 10–33, ulaştırma 49–53, tarım 01–03) | H2 için dolaylı standardizasyon (N02). Bu denetimdeki RR yalnız 3 yıldan | Mevcut ham yıllıklarda (Tablo 3.1.1/3.1.2); yalnız ayrıştırma işi |
| **İl × sektör grubu sigortalı payları** (yukarıdaki gruplar) | E_std'nin il bileşeni; SDID/SCM eşleştiricisi; madencilik ölüm riski | Tablo 1.11 zaten ayrıştırılıyor (88 NACE satırı), yalnız ek sütun |
| **Aylık il sigortalısı → yıllık ortalama maruziyet** | 2023'te stok paydası yanıltıcı (N05) | SGK aylık istatistikleri; indirme gerekir |
| **Payın kapsamı / aktif 4/1-a il serisi** | Pay ile payda uyumu (N04) | Tablo 1.7 (il × sigortalılık türü); ham dosyalarda var |
| **İl × ay iş kazası ölümü** (en azından 2023) | Deprem anı ölümlerini doğrudan ayırmak (N03) | SGK bilgi edinme başvurusu; alternatif İSİG aylık raporları (yöntem farkı not edilmeli) |
| İşyeri büyüklüğü dağılımı (il) | Küçük işyerlerinde risk ve kayıt dışılık; eşleştirici | Tablo 1.15 (ham dosyalarda var) |
| Geçici koruma altındaki Suriyeli nüfus oranı (il, yıl) | Kayıt dışı işgücü vekili; Hatay, Gaziantep, Kilis ve Şanlıurfa'da yüksek ve 2023'te değişken; kayıtsız kazalar SGK'ya girmez | Göç İdaresi; opsiyonel ama önerilir |
| Kayıt dışı istihdam oranı (İBBS-2) | Eşleştirici; bölge düzeyinde kaba | TÜİK; düşük öncelik |

Gerek görülmeyenler: GSYH (2025 eksik; eşleştirici olarak katkısı sınırlı), yapı ruhsatı (2023–24 kamu konutu kapsamı şüpheli, plan notu; doz için `kura_konut` daha iyi).

---

## 7. Plana özgü notlar
- Planda "tek tedavi zamanı olduğu için klasik event-study yeterli" yazıyor. Zaman açısından doğru, ama Elazığ 2020 erken tedavi olduğu için birim açısından değil (N08).
- Plan §6.1'de "ön dönem inşaat kaza oranı" eşleştiricisi geçiyor. İl × sektör kaza tablosu olmadığı için bu değişken yok; eşleştirici listesi güncellenmeli.
- Plan §7'deki "yapı izni m² paydası" önerisi bırakılmalı. TÜİK ruhsat serisinde 2023–25 kapsam değişikliği şüphesi var (plan notu) ve kamu konutları eksik olabilir.
- Plan §6.3'teki doz-yanıtta "11 gözlem + bootstrap" önerisi, N02 ve N07'deki eş-doğrusallık nedeniyle keşifsel olarak etiketlenmeli.

**Atıflar (yalnız temel kaynaklar):** Abadie, Diamond & Hainmueller (2010, JASA); Abadie (2021, JEL); Arkhangelsky, Athey, Hirshberg, Imbens & Wager (2021, AER); Ben-Michael, Feller & Rothstein (2021, JASA); Rambachan & Roth (2023, REStud); Roth (2022, AER: Insights); Conley & Taber (2011, REStat); Wooldridge (1999, J. Econometrics); Callaway, Goodman-Bacon & Sant'Anna (sürekli tedavili DiD, çalışma makalesi).
