# Deprem olmasaydı: deprem bölgesinde ciddi iş kazası sayısının ML karşı-olgusal tahmini

> Betik `scripts/deprem_olmasaydi.py`; ortak kod `src/deprem_isg/sayi_tahmin.py`. Çıktılar
> `reports/deprem_olmasaydi.csv`, `reports/deprem_olmasaydi.json`, `reports/sekil_deprem_olmasaydi.png`.
> Nedensel ön-analiz planının parçası değildir; dondurulmuş karar kuralını etkilemez.

**Sonuç.** Deprem bölgesinin 11 ilinde gözlenen ciddi iş kazası sayısı, ML modelinin "deprem olmasaydı" tahmininin
2023'te %4,9 altında, 2024'te %8,0 ve 2025'te %11,7 üstünde kaldı. 2024'te bu fark yaklaşık 1.100, 2025'te
yaklaşık 1.700 kazaya karşılık geliyor; rastgele seçilen 11 ilin %97'sinden fazlasında fark daha küçük. İki bulgu
bu farkın "deprem kaza riskini artırdı" diye okunmasını engelliyor:
- **Fark sigortalı artışıyla aynı büyüklükte.** Bölgede sigortalı sayısı 2025'e kadar diğer illerden 11,7 log
  puan fazla arttı. Bu artış hesaba katıldığında fark 2024'te −%1,7, 2025'te −%0,6; yani çalışan başına kaza
  sayısı deprem olmasaydı beklenecek düzeyde.
- **Deprem öncesinde de benzer fark var.** Aynı yöntem 2021 başlangıcıyla 2022'yi tahmin ettiğinde, deprem
  henüz olmamışken bölge tahminin %10,2 üstünde çıktı. Bölge depremden önce de diğer illerden hızlı ayrışıyordu.

Bu sonuç ana çalışmanın bulgusuyla tutarlı: kaza **oranındaki** deprem sonrası değişim, kestiriciye göre işaret
değiştiriyor ve büyük etkiler dışlanıyor (durum 4, belirsiz).

## 1. Kurulum

- **Model:** 2027 tahmin çalışmasında (`reports/tahmin_2027.md`) seçilen iki parçalı rastgele orman. Burada yeni
  bir seçim yapılmadı; hiperparametreler ve özellikler aynı.
- **Başlangıç yılı 2022**, depremden önceki son tam yıl. Model yalnız hedef yılı ≤ 2022 olan satırlarla eğitildi ve
  2022 özelliklerinden 2023, 2024 ve 2025'i tahmin etti (1, 2 ve 3 yıl sonrası). Hiçbir özellik deprem bilgisi
  taşımaz; sabit deprem bölgesi göstergesi sızıntı denetiminde modelden çıkarılmıştı.
- **Ulusal bileşen:** iki parçalı modelde Türkiye toplamının seyri ayrıca verilir. Burada depremden etkilenmeyen
  60 ilin (Donör-60) 2022'den hedef yılına gerçekleşen toplam değişimi kullanıldı. Komşu-10 depremden dolaylı
  etkilenmiş olabileceği için dışarıda bırakıldı.
- **Fark:** gözlenen toplam ÷ karşı-olgusal toplam − 1 (deprem bölgesi, 11 il).

## 2. Sonuçlar

| Yıl | Gözlenen | Deprem olmasaydı (ML) | Fark | Fark (%) | Rastgele 11 il %80 bandı | p (mekân plasebosu) |
|---|---|---|---|---|---|---|
| 2023 | 12.630 | 13.282 | −652 | −4,9 | −3,4 / +1,8 | 0,034 |
| 2024 | 14.691 | 13.608 | +1.083 | +8,0 | −4,9 / +4,9 | 0,027 |
| 2025 | 15.899 | 14.229 | +1.670 | +11,7 | −8,7 / +4,7 | 0,023 |

- **2023'teki eksi fark** depremin ilk etkisiyle uyumlu: göç, kapanan işyerleri ve kayıt aksaması kaza sayısını
  düşürmüş olabilir.
- **2024–2025'teki artı fark** yeniden yapım dönemine denk geliyor.

## 3. Plasebo testleri

**Mekân plasebosu.** Donör-60 içinden rastgele 11 il "deprem bölgesi" sayıldı (1000 çekiliş); ulusal bileşen kalan
donörlerden hesaplandı. Model bu illerin de deprem öncesi verisiyle eğitildiği için, bu dağılım yöntemin
deprem yokken ürettiği farkları gösterir. Gerçek farkın mutlak değeri, üç deprem sonrası yılın üçünde de
çekilişlerin %96'sından büyük.

**Zaman plasebosu.** Yöntem deprem öncesi başlangıç yıllarında uygulandı; burada fark sıfıra yakın çıkmalıydı.

| Başlangıç → hedef | Fark (%) | p (mekân plasebosu) |
|---|---|---|
| 2020 → 2021 | −3,7 | 0,51 |
| 2020 → 2022 | +3,9 | 0,66 |
| 2021 → 2022 | +10,2 | 0,057 |

2021 → 2022 farkı, deprem sonrası 2024 farkından büyük ve mekân plasebosunda sınırda. Bölgenin ciddi kaza sayısı
depremden önce de diğer illerden hızlı artıyordu. Ana çalışmada da bölgenin deprem öncesi eğilimi donör
dağılımının 99,94. yüzdeliğinde bulunmuştu. Bu nedenle deprem sonrası farkın ne kadarının deprem kaynaklı, ne
kadarının önceden süren ayrışma olduğu bu yöntemle ayrılamaz.

## 4. Fark nereden geliyor: sigortalı sayısı

Karşı-olgusal yalnız 2022'ye kadarki bilgiyi kullanır; depremden sonra bölgede istihdamın nasıl değiştiğini
bilmez. Bölgede sigortalı sayısı 2022'ye göre diğer illerden şu kadar fazla arttı (log puan): 2023'te 2,1,
2024'te 9,3, 2025'te 11,7.

Karşı-olgusal bu fazladan sigortalı artışı kadar yukarı çekildiğinde (kaza sayısı sigortalı sayısıyla orantılı
artsaydı varsayımı):

| Yıl | Gözlenen | Sigortalı artışına göre düzeltilmiş karşı-olgusal | Fark (%) |
|---|---|---|---|
| 2023 | 12.630 | 13.565 | −6,9 |
| 2024 | 14.691 | 14.937 | −1,7 |
| 2025 | 15.899 | 16.001 | −0,6 |

Deprem sonrası fazladan kazalar, fazladan çalışan sigortalı sayısıyla açıklanıyor. Çalışan başına ciddi kaza
sayısında 2024–2025'te belirgin bir artış görünmüyor.

## 5. Sınırlılıklar

- **Sigortalı düzeltmesi basit bir orantı varsayımıdır.** Yeni çalışanların sektörü (inşaat payı) ve deneyimi
  farklıysa risk orantılı artmayabilir. Ana çalışmanın oran kestiricileri bu konuyu daha ayrıntılı ele alır.
- **Sigortalı artışının kendisi deprem sonucudur.** Düzeltilmiş fark depremin "çalışan başına" etkisini, düzeltilmemiş
  fark ise toplam kaza sayısına etkisini (daha fazla çalışan dahil) gösterir; ikisi farklı sorulara cevaptır.
- **3 yıl sonrası tahmini (2025)** geriye dönük testte denenmemiş bir ufuktur; 2027 çalışmasında en uzun ufuk 2 yıldı.
- **Kayıt dışı çalışma ve geçici koruma altındaki çalışanlar** SGK verisinde yoktur; deprem sonrası bu kesimin
  bölgede arttığı biliniyorsa gerçek kaza sayısı daha yüksektir.
