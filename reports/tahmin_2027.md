# İl bazında ciddi iş kazası sayısı tahmini: 2026 ve 2027

> Betik `scripts/tahmin_2027.py`; ortak kod `src/deprem_isg/sayi_tahmin.py` (tohum 20230206).
> Çıktılar `reports/tahmin_2027.csv` (81 il × 2 yıl, %80 aralık), `reports/tahmin_2027.json` (geriye dönük test),
> `reports/tahmin_2027_onem.csv`, `reports/sekil_tahmin_2027.png`.
> Bu modül nedensel ön-analiz planının (plan-v1, plan-v1-ek-ml) parçası değildir; sonradan eklenen bir tahmin
> çalışmasıdır ve dondurulmuş karar kuralını etkilemez.

**Sonuç.** Seçilen model (iki parçalı rastgele orman) Türkiye genelinde 2027 için **169.412** ciddi iş kazası
tahmin ediyor (2025: 168.607; +%0,5). Deprem bölgesinin 11 ili için tahmin **16.622** (2025: 15.899; +%4,5).
Model iki yıl sonrası geriye dönük testinde il düzeyi hatayı en basit kıyasa göre %8,6'dan %8,1'e indirdi.
2025 yılı tasarım ve model seçiminde hiç kullanılmadığında da aynı model seçiliyor ve o yılda kıyası geçiyor
(%7,6'ya karşı %8,3). Bir yıl sonrası testinde kıyası geçemedi.

## 1. Görev

- **Hedef:** Her il için ciddi iş kazası sayısı (en az 5 gün iş göremezlik; `kaza_g5p`), 1 yıl (2026) ve 2 yıl
  (2027) sonrası. Ana hedef 2027.
- **Veri:** 81 il × 2016–2025 paneli (`data/processed/panel_il_yil.csv`). 2018 ciddi kaza sayısı kayıt kırılımı
  nedeniyle ne hedef ne özellik olarak kullanıldı. Göç verisi yalnız 2022 sonrası için olduğundan alınmadı.
- **Özellikler (15, yalnız tahmin anında bilinenler):** ciddi kaza ve tüm kaza sayısının düzeyi ve son yıllık
  değişimi, ciddi kazaların tüm kazalar içindeki payı, sigortalı sayısı ve değişimi, inşaat sigortalı payı ve
  değişimi, yapı ruhsatı ve iskân (bin kişi başına), ölüm hızı, deprem sonrası yıllarda deprem bölgesi göstergesi
  ve ağır hasarlı bina oranı.
- **Öğrenilen büyüklük:** sayının log oranı, z = log((y[t+h]+1)/(y[t]+1)); sayı tahmini (y[t]+1)·exp(ẑ) − 1.
  Eğitimde gözlemler √(y+1) ile ağırlıklandı.

## 2. Doğrulama: geriye dönük test

Her test yılı için model yalnız o tarihte bilinebilecek veriyle eğitildi. Örneğin 2025 için 2 yıl sonrası
tahmini, 2023 özelliklerinden ve hedef yılı en geç 2023 olan eğitim satırlarından üretildi. Test yılları:
1 yıl sonrası için 2022–2025, 2 yıl sonrası için 2023–2025.

Ölçütler, il düzeyinde gözlenen sayılara göre:
- **WAPE:** Σ|tahmin − gerçek| / Σ gerçek.
- **MAE** ve **RMSE:** kaza sayısı cinsinden.

İki kıyas kullanıldı:
- "geçen yıl aynen" (her il son yılın sayısını tekrarlar);
- "ulusal ortalama artış" (eğitim yıllarındaki ortalama değişim bütün illere uygulanır).

İki tasarım karşılaştırıldı:
- **Tek parça:** model ilin toplam değişimini öğrenir.
- **İki parça (hiyerarşik):** Türkiye toplamının son yıldaki düzeyinde kalacağı varsayılır; model yalnız ilin
  Türkiye'ye göre ayrışmasını öğrenir (z − Türkiye toplamının log değişimi).

| Tasarım | Model | WAPE, 1 yıl | WAPE, 2 yıl | MAE, 2 yıl | RMSE, 2 yıl | Deprem bölgesi toplam hatası, 2 yıl |
|---|---|---|---|---|---|---|
| — | Kıyas: geçen yıl aynen | **%6,3** | %8,6 | 179 | 348 | %15,8 |
| — | Kıyas: ulusal ortalama artış | %11,9 | %15,7 | 325 | 782 | %4,7 |
| Tek parça | Ridge | %9,3 | %17,3 | 359 | 898 | %9,6 |
| Tek parça | Rastgele orman | %12,7 | %20,7 | 430 | 1127 | %7,7 |
| Tek parça | Gradyan artırma | %11,0 | %20,4 | 423 | 1105 | %8,0 |
| İki parça | Ridge | %9,5 | %10,0 | 207 | 409 | %20,6 |
| İki parça | **Rastgele orman (seçilen)** | %6,7 | **%8,1** | **167** | **336** | %12,3 |
| İki parça | Gradyan artırma | %8,7 | %9,3 | 193 | 366 | %13,3 |

Değerler test yıllarının ortalamasıdır. Deprem bölgesi sütunu, 11 ilin toplam tahmininin mutlak oransal hatasıdır.

Yıl yıl, 2 yıl sonrası WAPE:

| Hedef yıl | Geçen yıl aynen | Rastgele orman (iki parça) |
|---|---|---|
| 2023 | %11,0 | %9,6 |
| 2024 | %6,6 | %7,0 |
| 2025 | %8,3 | %7,6 |

**Seçim kuralı:** 2 yıl sonrası testinde en düşük ortalama WAPE veren ML modeli. Kural, 2026 ve 2027 tahminlerine
bakılmadan uygulandı.

## 3. Sızıntı denetimi

Tahmin modellerinde sık karşılaşılan bir hata, test yılına ait bilginin eğitime ya da özelliklere karışmasıdır.
Dört kontrol yapıldı:

1. **Eğitim penceresi.** Her başlangıç yılı o için eğitim satırlarının hedef yılı ≤ o ve özellik yılı ≤ o − h;
   test satırlarının özellik yılı = o. Bütün katlarda kod içinde doğrulandı.
2. **Özelliklerin bilinme tarihi.** İlk sürümde iki özellik gelecek bilgisi taşıyordu ve çıkarıldı:
   - *Kura konutu sayısı* 2026'da açıklanan bir veridir; 2023 ve 2024 başlangıçlı testlerde henüz bilinmiyordu.
   - *Sabit deprem bölgesi göstergesi*, 11 ilin grubunu bütün yıllarda işaretliyordu. Bu grup 2023 depremiyle
     belirlendi; 2021–2022 başlangıçlı testlerde model, hangi illerin sonra deprem yaşayacağını "biliyordu".
     Deprem bilgisi artık yalnız deprem sonrası yıllarda (t ≥ 2023) giriyor.

   Ağır hasar oranı 2023 tarihlidir ve yalnız t ≥ 2023 satırlarında sıfırdan farklıdır; kaldı. Panelin üretiminde
   eksik değerleri gelecek yıllardan dolduran işlem (enterpolasyon, geriye doldurma) yoktur.
3. **Eksik değer doldurma ve ölçekleme** yalnız eğitim satırlarından öğrenilir (medyan, standartlaştırma, ridge'in
   ceza katsayısı seçimi).
4. **Hiç bakılmamış yıl testi.** Tasarım ve model seçimi yalnız 2023–2024 hedefleriyle yapıldığında da iki parçalı
   rastgele orman seçiliyor (seçim WAPE'si %8,3). 2025'te hatası %7,6, kıyasınki %8,3.

Sızıntılı ilk sürüm 2027 için deprem bölgesinde 17.487 (+%10,0) tahmin ediyordu; düzeltilmiş model 16.622
(+%4,5) veriyor. Farkın bir kısmı sızan grup göstergesinden geliyordu.

## 4. Tek parça tasarım neden başarısız oldu

Tek parça modellerin hepsi en basit kıyasın gerisinde kaldı ve Türkiye toplamını sistematik olarak fazla tahmin
etti.
- Eğitim yıllarında ciddi kazalar hızla arttı; 2020→2021 artışı tek yılda %33.
- Test yıllarında Türkiye toplamı yatay seyretti: 2023'te 166.870, 2024'te 168.654, 2025'te 168.607.
- Türkiye toplamı yalnız 9 yıllık bir seridir. Hiçbir model bu kadar az noktadan ulusal düzey kırılmalarını
  öğrenemez; modeller geçmişteki yüksek ortalama artışı geleceğe taşıdı.

İki parça tasarım bu bileşeni modelden ayırır. Model yalnız illerin birbirine göre ayrışmasını öğrenir; bunun için
81 il × 8 yıl gözlem vardır. Bu değişiklik 2 yıl sonrası WAPE'yi bütün ML modellerinde %17–21'den %8–10'a indirdi.

## 5. Tahminler

| | 2025 (gözlenen) | 2026 tahmini | 2027 tahmini |
|---|---|---|---|
| Türkiye | 168.607 | 169.185 | 169.412 |
| Deprem bölgesi (11 il) | 15.899 | 16.597 | 16.622 |

İl tahminleri ve %80 aralıkları `reports/tahmin_2027.csv` dosyasında. Aralıklar, seçilen modelin geriye dönük test
artıklarının 10. ve 90. yüzdeliklerinden il büyüklüğüne göre üç grupta hesaplandı. 2025'te ciddi kaza sayısına
göre gruplar: < 500, 500–2000, > 2000. Örnekler (2027):
- İstanbul: 28.170 (26.255–32.293)
- Ankara: 11.586 (10.798–13.282)
- Gaziantep: 5.223 (4.868–5.988)

2027'de en büyük oransal artış beklenen iller:
- Erzurum: +%12,2
- Şırnak: +%10,7
- Van: +%8,6
- Şanlıurfa: +%8,1

Deprem bölgesinde artış en çok Şanlıurfa (+%8,1), Gaziantep (+%6,7), Elazığ (+%6,6) ve Adana (+%5,8) için
bekleniyor; Adıyaman ve Kahramanmaraş yatay. En büyük düşüş küçük illerde: Tunceli 24'ten 18'e, Gümüşhane 52'den
42'ye. Bu illerde sayılar küçük olduğu için aralık geniştir.

## 6. Model neye dayanıyor

Permütasyon önemi, 2 yıl sonrası test yıllarında bir özellik karıştırıldığında WAPE'nin ne kadar arttığını ölçer
(dış örnek, 30 tekrar). En önemli dört özellik:

| Özellik | WAPE artışı (puan) |
|---|---|
| Sigortalı sayısı (log) | 0,81 |
| Tüm iş kazası sayısı (log) | 0,79 |
| Ciddi kaza sayısı (log) | 0,70 |
| İnşaat sigortalı payı | 0,51 |

Sonrakiler (son yıllık değişimler, ciddi kaza payı) 0,15 puanın altında. Yapı ruhsatı, iskân, ölüm hızı, hasar
ve deprem sonrası göstergesi tahmine katkı sağlamadı; önemleri sıfır ya da negatif.

## 7. Sınırlılıklar

- **Türkiye toplamı sabit varsayıldı.** Toplam son üç yılda yataydı. 2021'deki gibi bir ulusal kırılma olursa
  bütün il tahminleri aynı yönde kayar. Bu nedenle Türkiye toplamı için aralık verilmedi.
- **Test yılı sayısı az.** 2 yıl sonrası için 3 test yılı var. Rastgele ormanın kıyasa üstünlüğü 2023 ve 2025'te
  görülüyor, 2024'te yok; fark küçüktür.
- **Tasarım test sonuçları görüldükten sonra değişti.** İlk tasarım (tek parça) kıyası geçemedi; iki parça tasarım
  bunun ardından eklendi. İki tasarımın sonuçları da yukarıda raporlandı. 3. bölümdeki hiç bakılmamış yıl testi bu
  iyimserliği kısmen denetler, ama tasarım fikri 2025 dahil test sonuçları görülerek oluştu.
- **Deprem bölgesi tahmini belirsiz.** 2 yıl sonrası testinde bu 11 ilin toplamında seçilen modelin hatası %12,3;
  bölge, deprem nedeniyle geçmiş örüntülere en az benzeyen bölgedir.
- **Tahmin nedensel değildir.** Deprem bölgesine ait tahmin, yeniden yapımın kaza riskini artırıp artırmadığını
  söylemez.
- **Doğrulama zamanı.** SGK 2026 yıllığı yayımlandığında 2026 tahminleri gerçekleşen sayılarla karşılaştırılabilir.
