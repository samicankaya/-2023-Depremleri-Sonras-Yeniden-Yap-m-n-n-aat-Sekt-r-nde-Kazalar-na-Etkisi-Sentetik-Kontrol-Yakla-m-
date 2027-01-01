# ML karşı-olgusal: dondurma öncesi kör tanılar

> Betik `scripts/ml_karsi_olgusal.py --kor`. Deprem bölgesinin 2023 ve sonrası verisi kullanılmadı. Çekilişler birincil
> analizle aynı (`cekilisler.npy`'nin ilk satırları, tohum 20230206).

## 1. Öğrenici seçimi (yalnız Donör-60; ağırlıklı LOO-CV, hedef 2022→2024 ve 2022→2025 log hız değişimi) ve güç

| Öğrenici | LOO-CV MSE | RMSE | Plasebo çekilişi | Plasebo SD | MDE⁺ | MDE⁻ |
|---|---|---|---|---|---|---|
| ortalama | 0,00641 | 0,0800 | 1000 | 0,030 | 0,083 | 0,080 |
| ridge | 0,01127 | 0,1062 | 1000 | 0,051 | 0,133 | 0,154 |
| lasso | 0,00654 | 0,0809 | 1000 | 0,030 | 0,087 | 0,080 |
| orman **(seçilen)** | 0,00622 | 0,0789 | 5000 | 0,030 | 0,087 | 0,080 |
| gbm | 0,00763 | 0,0874 | 1000 | 0,032 | 0,099 | 0,083 |

Seçim kuralı (önceden): en düşük LOO-CV hatası → **orman**. Farklar küçüktür: öğreniciler donörlerde ağırlıklı
ortalama değişimi (A'nın ML karşılığı) ancak çok az geçebiliyor.

## 2. Eğilim kalıcılığı (yalnız Donör-60)

Hedef değişimin ön dönem log hız eğimine ağırlıklı regresyonu: b(2024) = 0,296, b(2025) = 0,046.
Tam doğrusal kalıcılıkta (B'nin varsayımı) b = 2 ve 3; eğilimsiz (A) b = 0. Donörlerde ön dönem eğilimi sonraki
değişimi büyük ölçüde taşımıyor.

## 3. ML zamanda plasebosu (ref 2020; ön 2017, 2019, 2020; sahte sonra 2021–2022; yalnız ≤ 2022 verisi)

Donörlerle eğitilen model deprem bölgesinin kendi 2021–22 değişimini tahmin eder; gerçek tedavi yoktur, ideal θ = 0.

| Öğrenici | Deprem bölgesi sahte θ | RI p (1000 çekiliş) | Yüzdelik |
|---|---|---|---|
| ortalama | +0,068 | 0,3377 | 83,2 |
| ridge | +0,030 | — | — |
| lasso | +0,069 | — | — |
| orman | +0,068 | 0,1918 | 90,5 |
| gbm | +0,055 | — | — |

## 4. Dağılım SHA-256
- `plasebo_gbm.npy`: `3f5e0ba83f94fa91edd99f0afe7da0a59ab6c4688d15346899f3a0236939c28b`
- `plasebo_lasso.npy`: `dc8f02ab415eda4b6600fc957d96faee6879d530ea70940e323f5ed519d2254c`
- `plasebo_orman.npy`: `3f0fe65a72a330ff9c7e159a4561960cdbbbe2ce5196b319195a41c7f7dc884a`
- `plasebo_ortalama.npy`: `b525ff70f1372981b8420bc2adae359b68e256688114b227f48bdb885b366e5a`
- `plasebo_ridge.npy`: `3cb61c1473e4989cb031e3db5e668c1320015af8526037d7a033febc1b5cd0a8`
- `zp_plasebo_orman.npy`: `4bf14e3bf2ce957070f63b5c68345d814aecf7734672427dbb92a5ed9783f46a`
- `zp_plasebo_ortalama.npy`: `301a81aa7a4a392676f6ebc8cadfaa8bdadaede86b9de437389bddd153018699`
