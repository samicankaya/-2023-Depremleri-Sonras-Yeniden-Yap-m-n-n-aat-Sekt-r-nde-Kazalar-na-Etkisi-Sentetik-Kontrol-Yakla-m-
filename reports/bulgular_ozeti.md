# Bulgular özeti

> Bütün sayılar dondurulmuş ön-analiz planının (`docs/on_analiz_plani_v1.md`, etiket `plan-v1`) ve ML ekinin
> (`docs/on_analiz_plani_v1_ek_ml.md`, etiket `plan-v1-ek-ml`) kestiricileriyle üretildi ve üç bağımsız denetimle
> doğrulandı (`reviews/tur3a_sonuc_denetimi.md`, `tur3b_saglamlik_denetimi.md`, `tur3c_ml_denetimi.md`).
> Ayrıntılı tablolar: `reports/sonuc_birincil.md`, `sonuc_saglamlik.md`, `sonuc_ml.md`. Plandan sapmalar:
> `docs/sapmalar.md`. Ölçek: log oran; parantezde yüzde değişim (e^θ − 1).

## 1. Ana bulgu: sonuç ön dönem eğilim varsayımına bağlı ve belirsiz

Deprem bölgesindeki illerde 2024–2025'te ciddi iş kazası hızının (5+ gün iş göremezlik, 4/1-a zorunlu sigortalı başına)
deprem olmasaydı beklenecek düzeye göre nasıl değiştiğini, tahminden önce dondurulmuş bir planda belirlenen iki
karşı-olgusal kestiriciyle ölçtük.

| Kestirici | Varsayım | θ_T | %95 RI aralığı | RI p |
|---|---|---|---|---|
| A — Poisson imputasyon, taban 2022 | 2022'deki fark sürer (paralel eğilim) | +0,068 (+%7,1) | [+0,003; +0,124] | 0,040 |
| B — Poisson imputasyon, doğrusal eğilim | Ön dönem göreli eğilimi doğrusal sürer | −0,055 (−%5,3) | [−0,118; +0,037] | 0,280 |
| C — SDID (eşlik eden) | Ağırlıklı 2022 farkı sürer | +0,045 (+%4,6) | [−0,008; +0,106] | 0,093 |
| ML — rastgele orman (ek; seçilen öğrenici) | 2022→2024/25 değişimi donör illerden öğrenilir | +0,042 (+%4,3) | [−0,022; +0,094] | 0,212 |
| ML — ağırlıklı ortalama / lasso (ek; eşdeğer CV başarısı) | aynı | +0,064 / +0,065 | [+0,007; +0,121] / [+0,004; +0,120] | 0,030 / 0,034 |

**Önceden belirlenmiş karar kuralı (A ∧ B): durum 4 — "ön dönem eğilim varsayımına bağlı, belirsiz".** A ve B
farklı işaret veriyor. Veriler, yeniden yapımın ciddi iş kazası hızını artırdığını da azalttığını da güvenilir
biçimde göstermiyor.

**Neden?** Deprem bölgesinde ciddi kaza hızı depremden önce de karşılaştırma illerine göre yılda ≈ %5,5 daha hızlı
artıyordu (0,054 log/yıl). Bu eğilim, rastgele seçilmiş 11'li donör gruplarının %99,9'undan büyüktür (Şekil 1). Sonucun
yönü, bu göreli artışın 2023 sonrasında sürüp sürmediğine bağlıdır:

- A bu artışın durduğunu varsayar. Tahmini, eğilimin sürmesiyle birebir uyumlu bir yıllık profile sahiptir
  (2023 −0,05; 2024 +0,04; 2025 +0,09). Yılda yalnızca ≈ 0,001'lik bir göreli eğilim bile aralığını 0'a değdirir.
  Önceden belirlenmiş koşullu randomizasyon testinde p = 0,10'dur. Bu nedenle A'nın p = 0,040'ı "etki var" diye
  sunulamaz.
- B artışın 2,5 yıl daha doğrusal sürdüğünü varsayar. Donör illerde ön dönem eğilimi 2024–25'e tam doğrusal
  taşınmaz (eğim katsayısı 0,30 ve 0,05, SE 0,26 ve 0,45; tam kalıcılıkta 2 ve 3); kısmi kalıcılık reddedilemez ve
  Deprem bölgesinin eğilimi donörlerin tipik aralığının dışındadır. Eğilimli ama etkisiz gruplarda B'nin beklenen değeri
  negatiftir (keşifsel, sapma #5). B'nin negatif işareti "azalma" diye okunamaz.
- Beş ön dönem yılı, eğilimin kalıcılığını ayırt etmeye yetmez.

**Güç.** Değiştirilebilirlik altında karar kuralı ciddi kazadaki ≈ %12'nin altındaki bir artışı %80 olasılıkla
saptayamaz (MDE 0,114). Ön dönem eğilimi hesaba katıldığında eşik eğilimin kalıcılığına bağlıdır: tam kalıcılıkta
≈ %10, karşılaştırma illerinde gözlenen kalıcılıkta (≈ ⅓) ≈ %20, kalıcılık yoksa ≈ %25. Gözlenen durum 4, kalıcılıktan
bağımsız olarak ≈ %22'nin üstündeki artışlarla bağdaşmaz (keşifsel; sapma #11, `reports/kesif_guc_kalicilik.md`).

## 2. Makine öğrenmesi karşı-olgusalı

Belirsizliğin kaynağı tek bir soru olduğundan (eğilim sürer mi?), karşı-olgusalı varsayım yerine **tedavi görmemiş
illerin deneyiminden öğrenen** ML modelleriyle de kurduk. Ek plan, birincil sonuçlar görüldükten sonra yazıldı ve ML
tahmini hesaplanmadan önce donduruldu (sapma #7).

- **Düzen:** Donör-60'ta, yalnız 2022 ve öncesine ait 17 il özelliğinden (kaza hızı düzeyi ve eğilimi, sektör yapısı,
  sigortalı büyümesi, stajyer/çırak payı, kişi başı GSYH vb.) 2022→2024 ve 2022→2025 log hız değişimi öğrenildi.
- **Öğrenici seçimi:** Yalnız donörlerde ağırlıklı birini-dışarıda-bırak çapraz doğrulamayla (LOO-CV) yapıldı.
  Rastgele orman en düşük hatayı verdi (RMSE 0,0789). Ancak ağırlıklı ortalamadan (0,0800) farkı gürültü düzeyinde
  (≈ %3, istatistiksel olarak ayırt edilemez; ağırlıkların etkin örneklemi ≈ 7). Lasso 0,0809, gradyan artırma
  0,0874, Ridge 0,1062. **İl özellikleri (ön dönem eğilimi dahil), deprem olmadan 2–3 yıllık kaza hızı değişimini
  neredeyse hiç öngörmüyor.**
- **Sonuç öğreniciye duyarlı:** Önceden seçilen rastgele orman θ_T = +0,042 (+%4,3), p 0,21 → ek plan cümlesi
  "ML karşı-olgusalına göre etki saptanamadı". Eşdeğer CV başarısındaki ağırlıklı ortalama ve lasso ise A'ya yakın
  +0,064 ve +0,065 (p 0,030 ve 0,034) verir. Ormanı bunlardan ayıran −0,022'lik düzeltme, deprem bölgesinin özellik
  profiline (düşük gelir, yüksek stajyer–çırak payı, hızlı artan ön dönem kaza hızı) dayanan bir dışdeğerlemedir. Bu
  büyüklükte bir düzeltme plasebo gruplarında görülmedi ve tedavi öncesi dönemde doğrulanamadı.
- **ML zamanda plasebosu:** Tedavi öncesi sahte testte bütün öğreniciler deprem bölgesinin 2021–22 göreli artışını
  ≈ +0,068 log ıskaladı (p 0,19). ML, deprem bölgesine özgü ön dönem artışını öngöremiyor.
- **Okuma:** ML karşı-olgusalı A'dan bağımsız bir kanıt değildir (donör plasebolarında corr = 0,97). Ön dönem
  artışının sürüp sürmeyeceği sorusunu çözmez ve önceden belirlenmiş karar kuralının "belirsiz" sonucunu değiştirmez.
  Olumsuz ama bilgilendirici bulgu: veri güdümlü karşı-olgusal, il özellikleri değişimi öngörmediği için pratikte
  eğilimsizlik varsayımına (A) indirgeniyor ve A–B ayrımını çözemiyor.

## 3. Heterojenlik (keşifsel, güç düşük)

| Hasar katmanı | A | B | Durum |
|---|---|---|---|
| Ağır-4 (Hatay, Kahramanmaraş, Adıyaman, Malatya) | +0,004 (p 0,97) | −0,068 (p 0,36) | 4 |
| Orta-4 (Osmaniye, Elazığ, Kilis, Gaziantep) | +0,115 (p 0,037) | −0,065 (p 0,39) | 4 |
| Hafif-3 (Diyarbakır, Şanlıurfa, Adana) | +0,076 (p 0,22) | −0,024 (p 0,77) | 4 |

Yeniden yapım yoğunluğuyla artan bir etki görülmedi. En ağır hasarlı dört ilde 2022 tabanlı tahmin sıfıra yakın.
Orta katmandaki pozitif A büyük ölçüde Gaziantep'ten geliyor. İl sırası ile afet konutu dozu arasındaki ilişki
negatif (Spearman ρ = −0,32, n = 11; betimsel). Katman MDE'leri 0,15–0,25 log olduğundan bu bulgular keşifseldir.

## 4. Sağlamlık

Önceden belirlenmiş bütün sağlamlık sürümlerinde (11 tedavi ve 60 karşılaştırma ilinin tek tek çıkarılması ile 9
tasarım değişikliği) θ_T için A pozitif (+0,033 … +0,098), B negatif (−0,069 … −0,003) kalır; iki θ_W sürümü (A +0,016
ve +0,078; B −0,062 ve −0,044) dahil karar **durum 4**'tür:

- resmî OHAL-10 tanımı;
- deprem bölgesindeki her ilin (11) ve her donörün (60) tek tek çıkarılması;
- aktif sigortalı paydası;
- 2025'in dışlanması (θ_T ve θ_W);
- 2016'nın eklenmesi;
- donör havuzu değişiklikleri (komşular dahil, 2023 net göç hızındaki değişimin en büyük olduğu 10 donör hariç, İstanbul hariç);
- eşit il ağırlıkları;
- iki gruplu sektör standardizasyonu.

A'nın anlamlılığı spesifikasyona duyarlıdır (θ_T sürümlerinde p 0,001–0,37; Gaziantep çıkarıldığında +0,033, p 0,37). B hiçbir
sürümde anlamlı değildir. Aktif paydalı A'nın küçük p'si (0,0014), deprem bölgesinde stajyer/çırak payının 2022'de
zirve yapıp düşmesinden kaynaklanan payda patikasından gelir; daha güçlü bir kanıt değildir.

**Keşifsel (sapma #10, `reports/kesif_payda_esaw.md`):** maruziyet √(S_{t−1}·S_t) alındığında A +0,099, B −0,019 …
−0,030; ESAW karşılığı 4 gün + 5+ gün toplamıyla A +0,063, B −0,069. Durum her tanımda 4; B'nin negatif büyüklüğü
payda tanımına duyarlıdır (aktif paydada −0,003), "azalma" bulgusu olarak okunmaz.

Tabanın ön dönem ortalaması alındığında tahminin büyümesi (A0 +0,18) ve 2025 dışlandığında küçülmesi (+0,04),
A'daki farkın deprem öncesi göreli yükselişin sürmesiyle uyumlu olduğunu gösterir.

**Farklı kestirim hedefi (sağlamlık sayılmaz).** Ciddi kaza **sayısı** (sabit 2022 paydası) ve **kişi başı yük**
(nüfus paydası) 2022 tabanlı projeksiyonun üstündedir (A +0,17 ve +0,19, p 0,0002). Bu artışın büyük kısmı kayıtlı
istihdamdaki genişlemedir. Ön dönem eğilimine göre düzeltildiğinde kaybolur (B +0,01 ve +0,03). Yani yeniden yapım
döneminde **daha çok ciddi kaza olmuştur, ama bunun sigortalı başına riskteki bir artıştan geldiği gösterilemez.**

## 5. İkincil sonuçlar (Holm, m = 4)

| Sonuç | Kestirici | θ_T | RI p | Holm p |
|---|---|---|---|---|
| Ölümlü iş kazası | A | +0,153 (+%16,5) | 0,152 | 0,371 |
| Tüm iş kazaları | B | −0,111 (−%10,5) | 0,077 | 0,308 |
| Geçici iş göremezlik günü / kaza (betimsel) | B | +0,084 (+%8,7) | 0,124 | 0,371 |
| θ_W (sektör bileşimi sabit ciddi kaza) | B | −0,056 (−%5,4) | 0,248 | 0,371 |

Çoklu test düzeltmesinden sonra hiçbiri anlamlı değil. Ölüm için güç düşüktür (MDE ≈ %36). θ_T − θ_W
(kompozisyon kanalı, betimsel): A'da +0,023, B'de +0,001. İnşaat payındaki artışın ciddi kaza hızına katkısı küçük.

## 6. Önerilen özet metni (makale)

> 6 Şubat 2023 depremlerinden etkilenen 11 ilde, 2024–2025'te ciddi iş kazası hızının deprem olmasaydı beklenecek
> düzeye göre nasıl değiştiğini, tahminden önce dondurulmuş bir analiz planıyla ve 60 karşılaştırma iliyle
> inceledik. 2022 farkının sürdüğünü varsayan Poisson imputasyon kestiricisi %7,1'lik bir artış verdi (%95
> randomizasyon aralığı +0,3…+13,2). Ancak bu illerde ciddi kaza hızı depremden önce de karşılaştırma illerine göre
> yılda yaklaşık %5,5 daha hızlı artıyordu. Bu artışın doğrusal sürdüğünü varsayan kestirici ise %5,3'lük bir
> azalma verdi (−11,1…+3,8). Karşılaştırma illerinin deneyiminden öğrenen makine öğrenmesi karşı-olgusalları ön
> dönem artışını öngöremedi: seçilen rastgele orman etki saptamadı (+%4,3, p = 0,21), eşdeğer başarıdaki eğilimsiz
> öğreniciler ise ilk kestiriciyle aynı sonucu verdi (+%6,6, p = 0,03). Önceden belirlenmiş karar kuralına göre sonuç, deprem öncesi
> göreli artışın sürüp sürmediğine bağlıdır ve belirsizdir: veriler, yeniden yapımın ciddi iş kazası hızını
> artırdığını da azalttığını da güvenilir biçimde göstermiyor. Ciddi kaza sayısı ise kayıtlı istihdamın
> genişlemesiyle birlikte 2022 tabanlı projeksiyonun üstüne çıktı. En ağır hasarlı illerde ayrı bir artış görülmedi. Bulgular önceden belirlenmiş bütün
> sağlamlık sürümlerinde (11 tedavi ve 60 karşılaştırma ilinin tek tek çıkarılması ile 9 tasarım değişikliği) aynıdır.
> Tasarım, eğilimin kalıcılığına bağlı olarak %10–25'in altındaki artışları güvenilir biçimde saptayamaz; ≈ %22'nin
> üstündeki artışlar dışlanır (keşifsel).

## 7. Sınırlılıklar

- İl × sektör kaza verisi yayımlanmadığından inşaat kanalı yalnız dolaylı ölçülür (θ_T − θ_W). SGK'dan talep edildi.
- Yıllık veri, 2023'ü deprem anı ve yeniden yapım dönemi olarak ayırmaya izin vermez. İl × ay verisi talep edildi.
- Kaza sayısının stajyer ve çırakları kapsayıp kapsamadığı yayımlanmamış. Payda yalnız zorunlu sigortalı.
- 2018 iş göremezlik kırılımındaki kayıt kırılması nedeniyle 2018 dışarıda. Ön dönem 5 yıl.
- Deprem sonrası göç ve 2023 EYT düzenlemesi paydayı etkiler; deprem bölgesinde deprem kaynaklı iş kaybından
  ayrıştırılamaz.
- Randomizasyon çıkarımının değiştirilebilirlik varsayımı ön dönemde sağlanmıyor (deprem bölgesi eğilimi %99,9
  yüzdelik). A'nın aralığı koşulludur.
- Birincil sonuç değişkeni, tur 1 denetiminde 2024–25 tahminleri görüldükten sonra seçildi (plan §0'da beyan edildi).
