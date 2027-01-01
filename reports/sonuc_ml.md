# ML karşı-olgusal sonuçları (ön-analiz planı ML eki)

> Ek plan `docs/on_analiz_plani_v1_ek_ml.md`, SHA-256 `7fc1b16630a524151244d9d218a7a9ce997678e471f7b9ef4c0fffec8f64e1d4` (etiket `plan-v1-ek-ml`). Betik
> `scripts/ml_karsi_olgusal.py --tahmin`. Birincil karar (A ∧ B, durum 4) bu sonuçla değişmez (ek plan §5).

| Öğrenici | θ_T | θ_2024 / θ_2025 | %95 RI aralığı | RI p | Plasebo yüzdeliği | Çekiliş |
|---|---|---|---|---|---|---|
| ortalama | **+0,064** (+%6,6) | +0,047 / +0,081 | [+0,007; +0,121] | 0,0300 | 98,6 | 1000 |
| ridge | **−0,004** (−%0,4) | −0,022 / +0,013 | [−0,103; +0,101] | 0,8012 | 40,0 | 1000 |
| lasso | **+0,065** (+%6,7) | +0,047 / +0,083 | [+0,004; +0,120] | 0,0340 | 98,4 | 1000 |
| orman **(birincil ML)** | **+0,042** (+%4,3) | +0,025 / +0,059 | [−0,022; +0,094] | 0,2120 | 89,4 | 5000 |
| gbm | **+0,030** (+%3,0) | +0,020 / +0,039 | [−0,047; +0,085] | 0,4136 | 79,4 | 1000 |

**Ek plan §5 cümlesi: "ML karşı-olgusalına göre etki saptanamadı".**

Zorunlu notlar (ek plan §5, §6.3–6.4):
- ML karşı-olgusalı A'dan bağımsız bir kanıt değildir: donör plasebolarında corr(orman, A) = 0,97, corr(orman, B) = 0,31.
- ML zamanda plasebosunda (ref 2020) model deprem bölgesinin tedavi öncesi 2021–22 değişimini +0,068 log kaçırdı
  (p 0,19); deprem bölgesine özgü ön dönem artışını öğrenemez. Eğilim yapısal ve kalıcıysa ML karşı-olgusalı yukarı yanlıdır.
- Donörlerde ön dönem eğilimi 2024–25'e büyük ölçüde taşınmıyor (b = 0,30 ve 0,05; tam kalıcılıkta 2 ve 3).
- Diğer öğreniciler ikincildir; ridge donör LOO-CV'de ortalamadan kötüdür (aşırı uyum), sonucu yorumlanmaz.
- Öğrenici duyarlılığı (tur 3c S3c-01): orman ile ortalama arasındaki LOO-CV farkı gürültü düzeyindedir; eşdeğer
  başarıdaki ortalama ve lasso A'ya yakın ve %5 düzeyinde anlamlıdır. "Etki saptanamadı" cümlesi yalnız seçilen
  öğreniciye aittir; ormanın deprem bölgesindeki −0,022'lik düzeltmesi plasebo gruplarında görülmemiş bir dışdeğerlemedir.
