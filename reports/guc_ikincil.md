# İkincil sonuçlar: güç ve ön dönem eğilim tanısı

> Tur 2b (H2b-02) gereği, **plan dondurulmadan önce** üretildi. Sonuç dönemi plasebosu yalnız Donör-60; ön dönem
> tanısı deprem bölgesinin yalnız 2022'ye kadarki verisi. Betik: `scripts/plasebo_ikincil.py`. Çekilişler birincil
> analizle aynı (10000 çekiliş, tohum 20230206).

## Donör plasebo dağılımları ve MDE (log; iki yönlü α = 0,05, güç %80)

| Ad | Tanım | Ortalama | SD | MDE⁺ | MDE⁻ |
|---|---|---|---|---|---|
| `olum_A` | ölüm, A (Holm p kaynağı) | -0,015 | 0,152 | 0,309 | 0,506 |
| `kaza_A` | tüm kazalar, A (raporlanır) | 0,000 | 0,050 | 0,156 | 0,129 |
| `kaza_B` | tüm kazalar, B (Holm p kaynağı) | -0,013 | 0,055 | 0,144 | 0,159 |
| `giggun_A` | geçici iş göremezlik günü / kaza, A (raporlanır) | -0,007 | 0,043 | 0,108 | 0,136 |
| `giggun_B` | geçici iş göremezlik günü / kaza, B (Holm p; betimsel) | -0,007 | 0,055 | 0,159 | 0,153 |
| `thetaW_A` | θ_W, A (raporlanır) | 0,001 | 0,029 | 0,081 | 0,080 |
| `thetaW_B` | θ_W, B (Holm p kaynağı) | -0,007 | 0,041 | 0,104 | 0,122 |

## Deprem bölgesine özgü ön dönem doğrusal eğilimi (B modelinin eğilim katsayısı, yıl başına log)

| Sonuç / payda | Deprem bölgesi | Plasebo ort. (SD) | Yüzdelik |
|---|---|---|---|
| `olum` / sigortali | 0,0065 | 0,0051 (0,0306) | 50,9 |
| `kaza` / sigortali | 0,0573 | 0,0048 (0,0173) | 100,0 |
| `gig_gun` / kaza | -0,0231 | 0,0008 (0,0117) | 1,0 |
| `kaza_g5p` / E_kaza_g5p_std | 0,0468 | 0,0028 (0,0162) | 99,7 |

Ön dönem: ölümde 2017–2022 (2018 dahil), diğerlerinde 2017 + 2019–2022.

## Dağılım SHA-256
- `ik_olum_A.npy`: `227f4c00d0fd758c222033aece62e7152db29d5c238901248cef6470b8fc434e`
- `ik_kaza_A.npy`: `5c5e6b544c258ee4ba476d2010f772c93c24b0d92f2cf944173d51e080cb5233`
- `ik_kaza_B.npy`: `f93af58fc117f35ee1836ecac266bb142adc5faa771c85ece0dfedcbaac95704`
- `ik_giggun_A.npy`: `f11001ab8a200e84284eaddb29e17eec8949b9728fa90e39d9df77e5a3fefb29`
- `ik_giggun_B.npy`: `844547f06ba5d0aec511accaf0fa80b012635aa27acb138bd9b8c7b2d03964c3`
- `ik_thetaW_A.npy`: `207e58b1e64ecfe713daa9c80002a2633af72735221856cf17f9f6cbbb774bdd`
- `ik_thetaW_B.npy`: `24e1c2ffe5b38faf156b8506c9d4802b8de05907c409f3649367549539622536`
