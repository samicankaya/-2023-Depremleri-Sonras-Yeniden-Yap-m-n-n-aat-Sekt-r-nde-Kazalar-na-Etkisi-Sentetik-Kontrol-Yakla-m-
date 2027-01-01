# Veri kalite raporu — il × yıl paneli

Üretim: 2027-01-01 17:31 · Kod sürümü: 0.1.0 · git: `7dbb99d+değişiklik`

Çıktı: `data/processed/panel_il_yil.csv` — 810 satır × 60 sütun. SHA-256 (LF baytları): `d6325c2cbf0652f792782548d501625700cd5323859014f31c9822969c930d5a`

Kod özeti (src/ + scripts/ .py, SHA-256): `c3201835c1c3c8f941052c2a2e8501afae8ef80c6dec1d87215246eb7f57af76`

## 1. Özet

- Ayrıştırma kontrolleri: **357 / 357 geçti** (ayrıca 53 bilgi kaydı: ile atanmamış hacim, dipnotlar, sınıflama etiketleri)
- Panel kontrolleri (ZORUNLU): **18 / 18 geçti**
- İnsan incelemesi gereken aykırı sıçrama: **359**

## 2. Panel kontrolleri

| sinif | kontrol | sonuc | detay |
|---|---|---|---|
| ZORUNLU | birincil anahtar (plaka, yil) benzersiz | GEÇTİ |  |
| ZORUNLU | dengeli panel: 81 il × 10 yıl | GEÇTİ | 810 satır |
| ZORUNLU | sütunlar = veri sözlüğü | GEÇTİ |  |
| ZORUNLU | SGK sayım/maruziyet değişkenlerinde eksik yok | GEÇTİ | {} |
| ZORUNLU | negatif değer yok (net göç hızı hariç) | GEÇTİ | {} |
| ZORUNLU | kaza ≥ 5+ gün kazası; kaza = E + K | GEÇTİ |  |
| ZORUNLU | kaza = iş göremezlik süresi kırılımlarının toplamı | GEÇTİ |  |
| ZORUNLU | insaat_sigortali ≤ sigortali | GEÇTİ |  |
| ZORUNLU | 0 < sigortali/nufus < 1 | GEÇTİ | aralık 0.038–0.304 |
| ZORUNLU | deprem11 = 11 il; ohal10 = 10 il ⊂ deprem11 (Elazığ hariç); komsu1 = 10 il, tedavi dışı | GEÇTİ |  |
| ZORUNLU | ayrıştırma kontrollerinin tamamı geçti | GEÇTİ | 357 kontrol, 0 başarısız |
| ZORUNLU | deprem11 illerinde doz değişkenleri pozitif | GEÇTİ |  |
| ZORUNLU | Σ kura_konut (2023 kesiti) = SBB toplamı 433.667 | GEÇTİ |  |
| ZORUNLU | 2018 şiddet kırılımı işaretli; birincil oran 2018'de NA | GEÇTİ |  |
| ZORUNLU | nufus beklenen yıllarda (2016–2025) tam | GEÇTİ | eksik=0 |
| ZORUNLU | ruhsat_daire beklenen yıllarda (2016–2025) tam | GEÇTİ | eksik=0 |
| ZORUNLU | gsyh_kisi_pps beklenen yıllarda (2016–2024) tam | GEÇTİ | eksik=0 |
| ZORUNLU | net_goc_hizi beklenen yıllarda (2022–2025) tam | GEÇTİ | eksik=0 |
| UYARI | il düzeyi yıl-yıl ≥2× / ≤½ sıçramalar (insan incelemesi) | İŞARET | 359 işaret; kaza≥50, kaza_g5p≥30, olum≥10, gig_gun≥5000, sig_ik≥30, sigortali≥1000, insaat_sigortali≥500, nufus≥10000, ruhsat_daire≥2000 |

## 3. İle atanmamış hacim (SGK Toplam satırına dahil, il panelinde yok)

SGK il tablolarında 'Bilinmeyen' il ve 'Sigortalılığı sona erdikten sonra meslek hastalığı teşhisi konulan' satırları ile atanamaz. İş kazası ve ölümde ihmal edilebilir; meslek hastalığında büyüktür → `mh` il karşılaştırmalarında temkinli kullanılmalı.

| yil | tablo | kontrol | detay |
|---|---|---|---|
| 2016 | Tablo 3.2 | ile atanmamış hacim [mh] | 175 (29.31%) — Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | ile atanmamış hacim [kaza_e] | 1 (0.00%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | ile atanmamış hacim [kaza_k] | 2 (0.00%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | ile atanmamış hacim [kaza] | 3 (0.00%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | ile atanmamış hacim [mh] | 173 (25.04%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2018 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | 298 (28.54%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2019 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | 181 (16.64%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2020 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | 151 (16.63%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2021 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | 169 (14.00%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2022 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | 92 (9.65%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2023 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | 176 (18.62%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2024 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | 116 (13.06%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2025 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | 101 (11.03%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |

## 4. Ulusal seriler (Σ 81 il)

| yil | kaza | kaza_g5p | olum | sig_ik | gig_gun | sigortali | insaat_sigortali | nufus | kaza_100k | olum_100k | insaat_payi_% | g5p_payi_% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2016 | 286,068 | 100,519 | 1,405 | 4,447 | 3,453,702 | 13,415,843 | 1,887,099 | 79,814,871 | 2,132.3 | 10.5 | 14.1 | 35.1 |
| 2017 | 359,650 | 118,410 | 1,633 | 3,987 | 3,996,873 | 14,477,817 | 2,083,438 | 80,810,525 | 2,484.1 | 11.3 | 14.4 | 32.9 |
| 2018 | 430,985 | 56,975 | 1,541 | 3,773 | 2,488,001 | 14,229,170 | 1,601,184 | 82,003,882 | 3,028.9 | 10.8 | 11.3 | 13.2 |
| 2019 | 422,463 | 112,802 | 1,147 | 4,318 | 3,627,934 | 14,314,313 | 1,294,788 | 83,154,997 | 2,951.3 | 8.0 | 9.0 | 26.7 |
| 2020 | 384,262 | 113,368 | 1,231 | 3,183 | 3,492,824 | 15,203,423 | 1,587,666 | 83,614,362 | 2,527.5 | 8.1 | 10.4 | 29.5 |
| 2021 | 511,084 | 151,180 | 1,382 | 3,123 | 4,650,312 | 16,169,679 | 1,630,678 | 84,680,273 | 3,160.8 | 8.5 | 10.1 | 29.6 |
| 2022 | 588,823 | 162,842 | 1,517 | 4,085 | 4,808,409 | 17,332,991 | 1,808,486 | 85,279,553 | 3,397.1 | 8.8 | 10.4 | 27.7 |
| 2023 | 681,401 | 166,870 | 1,966 | 3,358 | 4,817,279 | 16,406,420 | 1,928,297 | 85,372,377 | 4,153.3 | 12.0 | 11.8 | 24.5 |
| 2024 | 733,646 | 168,654 | 1,897 | 3,626 | 4,775,544 | 16,602,868 | 1,991,728 | 85,664,944 | 4,418.8 | 11.4 | 12.0 | 23.0 |
| 2025 | 766,039 | 168,607 | 1,931 | 3,372 | 4,639,930 | 16,943,851 | 2,126,760 | 86,092,168 | 4,521.0 | 11.4 | 12.6 | 22.0 |

## 5. Gruplar: Deprem bölgesi (tedavi), Komşu-10 (birinci halka), Donör-60

| grup | yil | kaza | olum | kaza_g5p | sigortali | insaat_sigortali | kaza_100k | olum_100k | g5p_100k | insaat_payi_% |
|---|---|---|---|---|---|---|---|---|---|---|
| Deprem bölgesi | 2016 | 14,456 | 147 | 5,559 | 1,344,818 | 212,305 | 1,074.9 | 10.9 | 413.4 | 15.8 |
| Deprem bölgesi | 2017 | 19,665 | 208 | 6,857 | 1,511,489 | 236,441 | 1,301.0 | 13.8 | 453.7 | 15.6 |
| Deprem bölgesi | 2018 | 24,090 | 197 | 3,851 | 1,504,959 | 189,291 | 1,600.7 | 13.1 | 255.9 | 12.6 |
| Deprem bölgesi | 2019 | 24,558 | 142 | 7,173 | 1,502,450 | 146,310 | 1,634.5 | 9.5 | 477.4 | 9.7 |
| Deprem bölgesi | 2020 | 26,618 | 162 | 8,085 | 1,653,497 | 207,538 | 1,609.8 | 9.8 | 489.0 | 12.6 |
| Deprem bölgesi | 2021 | 36,671 | 190 | 10,967 | 1,773,780 | 210,970 | 2,067.4 | 10.7 | 618.3 | 11.9 |
| Deprem bölgesi | 2022 | 42,252 | 199 | 12,694 | 1,888,625 | 236,716 | 2,237.2 | 10.5 | 672.1 | 12.5 |
| Deprem bölgesi | 2023 | 47,514 | 319 | 12,630 | 1,821,517 | 322,357 | 2,608.5 | 17.5 | 693.4 | 17.7 |
| Deprem bölgesi | 2024 | 59,094 | 319 | 14,691 | 1,964,908 | 408,877 | 3,007.5 | 16.2 | 747.7 | 20.8 |
| Deprem bölgesi | 2025 | 64,064 | 319 | 15,899 | 2,048,369 | 438,700 | 3,127.6 | 15.6 | 776.2 | 21.4 |
| Donör-60 | 2016 | 258,042 | 1,135 | 89,658 | 11,344,242 | 1,549,973 | 2,274.7 | 10.0 | 790.3 | 13.7 |
| Donör-60 | 2017 | 323,927 | 1,299 | 105,374 | 12,143,659 | 1,705,308 | 2,667.5 | 10.7 | 867.7 | 14.0 |
| Donör-60 | 2018 | 388,997 | 1,223 | 49,838 | 11,915,313 | 1,307,224 | 3,264.7 | 10.3 | 418.3 | 11.0 |
| Donör-60 | 2019 | 379,076 | 888 | 100,415 | 11,988,557 | 1,058,096 | 3,162.0 | 7.4 | 837.6 | 8.8 |
| Donör-60 | 2020 | 338,995 | 969 | 99,978 | 12,645,608 | 1,259,552 | 2,680.7 | 7.7 | 790.6 | 10.0 |
| Donör-60 | 2021 | 448,705 | 1,072 | 133,086 | 13,416,881 | 1,279,644 | 3,344.3 | 8.0 | 991.9 | 9.5 |
| Donör-60 | 2022 | 515,283 | 1,171 | 142,276 | 14,383,269 | 1,416,434 | 3,582.5 | 8.1 | 989.2 | 9.8 |
| Donör-60 | 2023 | 592,256 | 1,489 | 145,903 | 13,569,953 | 1,436,963 | 4,364.5 | 11.0 | 1,075.2 | 10.6 |
| Donör-60 | 2024 | 629,913 | 1,425 | 144,610 | 13,614,529 | 1,420,253 | 4,626.8 | 10.5 | 1,062.2 | 10.4 |
| Donör-60 | 2025 | 662,640 | 1,477 | 144,291 | 13,841,882 | 1,527,346 | 4,787.2 | 10.7 | 1,042.4 | 11.0 |
| Komşu-10 | 2016 | 13,570 | 123 | 5,302 | 726,783 | 124,821 | 1,867.1 | 16.9 | 729.5 | 17.2 |
| Komşu-10 | 2017 | 16,058 | 126 | 6,179 | 822,669 | 141,689 | 1,951.9 | 15.3 | 751.1 | 17.2 |
| Komşu-10 | 2018 | 17,898 | 121 | 3,286 | 808,898 | 104,669 | 2,212.6 | 15.0 | 406.2 | 12.9 |
| Komşu-10 | 2019 | 18,829 | 117 | 5,214 | 823,306 | 90,382 | 2,287.0 | 14.2 | 633.3 | 11.0 |
| Komşu-10 | 2020 | 18,649 | 100 | 5,305 | 904,318 | 120,576 | 2,062.2 | 11.1 | 586.6 | 13.3 |
| Komşu-10 | 2021 | 25,708 | 120 | 7,127 | 979,018 | 140,064 | 2,625.9 | 12.3 | 728.0 | 14.3 |
| Komşu-10 | 2022 | 31,288 | 147 | 7,872 | 1,061,097 | 155,336 | 2,948.6 | 13.9 | 741.9 | 14.6 |
| Komşu-10 | 2023 | 41,631 | 158 | 8,337 | 1,014,950 | 168,977 | 4,101.8 | 15.6 | 821.4 | 16.6 |
| Komşu-10 | 2024 | 44,639 | 153 | 9,353 | 1,023,431 | 162,598 | 4,361.7 | 14.9 | 913.9 | 15.9 |
| Komşu-10 | 2025 | 39,335 | 135 | 8,417 | 1,053,600 | 160,714 | 3,733.4 | 12.8 | 798.9 | 15.3 |

## 6. Aykırı yıl-yıl sıçramalar (≥2× veya ≤½; max(önceki, şimdiki) ≥ taban)

Tabanlar: `kaza` ≥ 50, `kaza_g5p` ≥ 30, `olum` ≥ 10, `gig_gun` ≥ 5000, `sig_ik` ≥ 30, `sigortali` ≥ 1000, `insaat_sigortali` ≥ 500, `nufus` ≥ 10000, `ruhsat_daire` ≥ 2000. Sıra: değişken, OHAL önce, |z| büyükten küçüğe. |z| < 2 olan ölüm sıçramaları büyük olasılıkla Poisson gürültüsüdür.

| degisken | il | plaka | yil | onceki | deger | kat | z | deprem11 |
|---|---|---|---|---|---|---|---|---|
| gig_gun | Elazığ | 23 | 2018 | 14,429 | 7,036 | 0.5 | -50.5 | 1 |
| gig_gun | Konya | 42 | 2018 | 89,480 | 43,909 | 0.5 | -124.8 | 0 |
| gig_gun | Karaman | 70 | 2018 | 27,345 | 11,118 | 0.4 | -82.7 | 0 |
| gig_gun | Yalova | 77 | 2019 | 12,944 | 28,066 | 2.2 | 74.7 | 0 |
| gig_gun | Trabzon | 61 | 2018 | 23,621 | 11,036 | 0.5 | -67.6 | 0 |
| gig_gun | Ordu | 52 | 2018 | 14,711 | 7,329 | 0.5 | -49.7 | 0 |
| gig_gun | Erzurum | 25 | 2018 | 12,415 | 5,846 | 0.5 | -48.6 | 0 |
| gig_gun | Rize | 53 | 2018 | 7,314 | 2,590 | 0.3 | -47.5 | 0 |
| gig_gun | Siirt | 56 | 2019 | 1,537 | 5,496 | 3.6 | 47.2 | 0 |
| gig_gun | Edirne | 22 | 2018 | 10,022 | 4,409 | 0.4 | -46.7 | 0 |
| gig_gun | Giresun | 28 | 2018 | 10,309 | 4,639 | 0.5 | -46.4 | 0 |
| gig_gun | Tokat | 60 | 2018 | 8,932 | 4,207 | 0.5 | -41.2 | 0 |
| gig_gun | Rize | 53 | 2019 | 2,590 | 6,494 | 2.5 | 41.0 | 0 |
| gig_gun | Edirne | 22 | 2019 | 4,409 | 9,174 | 2.1 | 40.9 | 0 |
| gig_gun | Mardin | 47 | 2018 | 5,569 | 2,510 | 0.5 | -34.0 | 0 |
| gig_gun | Bingöl | 12 | 2018 | 5,231 | 2,431 | 0.5 | -32.0 | 0 |
| gig_gun | Mardin | 47 | 2017 | 2,705 | 5,569 | 2.1 | 31.5 | 0 |
| insaat_sigortali | Elazığ | 23 | 2020 | 9,538 | 30,875 | 3.2 | 106.1 | 1 |
| insaat_sigortali | Adıyaman | 2 | 2023 | 10,632 | 23,822 | 2.2 | 71.1 | 1 |
| insaat_sigortali | Mardin | 47 | 2018 | 21,773 | 10,498 | 0.5 | -62.8 | 0 |
| insaat_sigortali | Şırnak | 73 | 2017 | 4,402 | 10,388 | 2.4 | 49.2 | 0 |
| insaat_sigortali | Ardahan | 75 | 2019 | 4,803 | 1,099 | 0.2 | -48.2 | 0 |
| insaat_sigortali | Ardahan | 75 | 2017 | 2,254 | 5,587 | 2.5 | 37.6 | 0 |
| kaza | Adıyaman | 2 | 2024 | 1,209 | 2,663 | 2.2 | 23.4 | 1 |
| kaza | Artvin | 8 | 2022 | 1,522 | 572 | 0.4 | -20.8 | 0 |
| kaza | Artvin | 8 | 2017 | 249 | 568 | 2.3 | 11.2 | 0 |
| kaza | Ağrı | 4 | 2022 | 177 | 442 | 2.5 | 10.7 | 0 |
| kaza | Ardahan | 75 | 2019 | 282 | 88 | 0.3 | -10.1 | 0 |
| kaza | Ardahan | 75 | 2017 | 36 | 182 | 5.1 | 9.9 | 0 |
| kaza | Şırnak | 73 | 2017 | 117 | 300 | 2.6 | 9.0 | 0 |
| kaza | Bayburt | 69 | 2021 | 48 | 184 | 3.8 | 8.9 | 0 |
| kaza | Siirt | 56 | 2018 | 124 | 301 | 2.4 | 8.6 | 0 |
| kaza | Muş | 49 | 2017 | 49 | 165 | 3.4 | 7.9 | 0 |
| kaza | Erzincan | 24 | 2017 | 177 | 356 | 2.0 | 7.8 | 0 |
| kaza | Ardahan | 75 | 2020 | 88 | 26 | 0.3 | -5.8 | 0 |
| kaza | Hakkari | 30 | 2018 | 79 | 168 | 2.1 | 5.7 | 0 |
| kaza | Hakkari | 30 | 2017 | 29 | 79 | 2.7 | 4.8 | 0 |
| kaza | Bayburt | 69 | 2017 | 28 | 67 | 2.4 | 4.0 | 0 |
| kaza | Ardahan | 75 | 2021 | 26 | 52 | 2.0 | 2.9 | 0 |
| kaza_g5p | Adana | 1 | 2019 | 769 | 1,675 | 2.2 | 18.3 | 1 |
| kaza_g5p | Adana | 1 | 2018 | 1,572 | 769 | 0.5 | -16.6 | 1 |
| kaza_g5p | Kahramanmaraş | 46 | 2019 | 253 | 679 | 2.7 | 14.0 | 1 |
| kaza_g5p | Kahramanmaraş | 46 | 2018 | 571 | 253 | 0.4 | -11.1 | 1 |
| kaza_g5p | Adıyaman | 2 | 2024 | 233 | 507 | 2.2 | 10.1 | 1 |
| kaza_g5p | Osmaniye | 80 | 2018 | 505 | 237 | 0.5 | -9.8 | 1 |
| kaza_g5p | Elazığ | 23 | 2018 | 326 | 158 | 0.5 | -7.6 | 1 |
| kaza_g5p | Şanlıurfa | 63 | 2018 | 189 | 79 | 0.4 | -6.7 | 1 |
| kaza_g5p | Adıyaman | 2 | 2018 | 152 | 72 | 0.5 | -5.3 | 1 |
| kaza_g5p | Kilis | 79 | 2021 | 38 | 78 | 2.0 | 3.7 | 1 |
| kaza_g5p | İstanbul | 34 | 2018 | 24,208 | 10,410 | 0.4 | -74.2 | 0 |
| kaza_g5p | İstanbul | 34 | 2019 | 10,410 | 22,186 | 2.1 | 65.2 | 0 |
| kaza_g5p | İzmir | 35 | 2018 | 10,631 | 4,587 | 0.4 | -49.0 | 0 |
| kaza_g5p | İzmir | 35 | 2019 | 4,587 | 10,337 | 2.2 | 47.1 | 0 |
| kaza_g5p | Bursa | 16 | 2018 | 8,375 | 3,643 | 0.4 | -43.2 | 0 |
| kaza_g5p | Kocaeli | 41 | 2018 | 9,910 | 4,902 | 0.5 | -41.1 | 0 |
| kaza_g5p | Bursa | 16 | 2019 | 3,643 | 7,363 | 2.0 | 35.5 | 0 |
| kaza_g5p | Manisa | 45 | 2018 | 5,896 | 2,685 | 0.5 | -34.7 | 0 |
| kaza_g5p | Antalya | 7 | 2019 | 1,202 | 3,464 | 2.9 | 33.1 | 0 |
| kaza_g5p | Manisa | 45 | 2019 | 2,685 | 5,715 | 2.1 | 33.1 | 0 |
| kaza_g5p | Kayseri | 38 | 2018 | 3,567 | 1,423 | 0.4 | -30.4 | 0 |
| kaza_g5p | Tekirdağ | 59 | 2019 | 1,822 | 4,116 | 2.3 | 29.8 | 0 |
| kaza_g5p | Zonguldak | 67 | 2019 | 994 | 2,734 | 2.8 | 28.5 | 0 |
| kaza_g5p | Tekirdağ | 59 | 2018 | 3,947 | 1,822 | 0.5 | -28.0 | 0 |
| kaza_g5p | Denizli | 20 | 2018 | 2,671 | 1,067 | 0.4 | -26.2 | 0 |
| kaza_g5p | Eskişehir | 26 | 2018 | 2,577 | 1,050 | 0.4 | -25.4 | 0 |
| kaza_g5p | Kayseri | 38 | 2019 | 1,423 | 3,118 | 2.2 | 25.2 | 0 |
| kaza_g5p | Antalya | 7 | 2018 | 2,726 | 1,202 | 0.4 | -24.3 | 0 |
| kaza_g5p | Muğla | 48 | 2019 | 720 | 1,967 | 2.7 | 24.1 | 0 |
| kaza_g5p | Zonguldak | 67 | 2018 | 2,298 | 994 | 0.4 | -22.7 | 0 |
| kaza_g5p | Denizli | 20 | 2019 | 1,067 | 2,362 | 2.2 | 22.1 | 0 |
| kaza_g5p | Eskişehir | 26 | 2019 | 1,050 | 2,315 | 2.2 | 21.8 | 0 |
| kaza_g5p | Konya | 42 | 2018 | 2,140 | 942 | 0.4 | -21.6 | 0 |
| kaza_g5p | Konya | 42 | 2019 | 942 | 2,034 | 2.2 | 20.0 | 0 |
| kaza_g5p | Muğla | 48 | 2018 | 1,689 | 720 | 0.4 | -19.7 | 0 |
| kaza_g5p | Aydın | 9 | 2018 | 1,505 | 617 | 0.4 | -19.3 | 0 |
| kaza_g5p | Aydın | 9 | 2019 | 617 | 1,466 | 2.4 | 18.6 | 0 |
| kaza_g5p | Yalova | 77 | 2019 | 360 | 1,050 | 2.9 | 18.4 | 0 |
| kaza_g5p | Bilecik | 11 | 2018 | 1,431 | 612 | 0.4 | -18.1 | 0 |
| kaza_g5p | Balıkesir | 10 | 2019 | 524 | 1,277 | 2.4 | 17.7 | 0 |
| kaza_g5p | Balıkesir | 10 | 2018 | 1,259 | 524 | 0.4 | -17.4 | 0 |
| kaza_g5p | Karabük | 78 | 2018 | 951 | 340 | 0.4 | -17.0 | 0 |
| kaza_g5p | Karaman | 70 | 2018 | 851 | 297 | 0.3 | -16.4 | 0 |
| kaza_g5p | Bilecik | 11 | 2019 | 612 | 1,283 | 2.1 | 15.4 | 0 |
| kaza_g5p | Düzce | 81 | 2019 | 360 | 875 | 2.4 | 14.7 | 0 |
| kaza_g5p | Bolu | 14 | 2019 | 264 | 721 | 2.7 | 14.6 | 0 |
| kaza_g5p | Kütahya | 43 | 2018 | 1,017 | 476 | 0.5 | -14.0 | 0 |
| kaza_g5p | Düzce | 81 | 2018 | 815 | 360 | 0.4 | -13.3 | 0 |
| kaza_g5p | Karabük | 78 | 2019 | 340 | 784 | 2.3 | 13.2 | 0 |
| kaza_g5p | Trabzon | 61 | 2018 | 515 | 183 | 0.4 | -12.6 | 0 |
| kaza_g5p | Yalova | 77 | 2018 | 756 | 360 | 0.5 | -11.9 | 0 |
| kaza_g5p | Karaman | 70 | 2019 | 297 | 645 | 2.2 | 11.3 | 0 |
| kaza_g5p | Uşak | 64 | 2018 | 704 | 347 | 0.5 | -11.0 | 0 |
| kaza_g5p | Trabzon | 61 | 2019 | 183 | 458 | 2.5 | 10.9 | 0 |
| kaza_g5p | Bolu | 14 | 2018 | 565 | 264 | 0.5 | -10.5 | 0 |
| kaza_g5p | Erzurum | 25 | 2018 | 299 | 103 | 0.3 | -9.8 | 0 |
| kaza_g5p | Sivas | 58 | 2018 | 392 | 166 | 0.4 | -9.6 | 0 |
| kaza_g5p | Ordu | 52 | 2018 | 359 | 146 | 0.4 | -9.5 | 0 |
| kaza_g5p | Afyonkarahisar | 3 | 2018 | 408 | 180 | 0.4 | -9.4 | 0 |
| kaza_g5p | Kırşehir | 40 | 2018 | 376 | 161 | 0.4 | -9.3 | 0 |
| kaza_g5p | Edirne | 22 | 2018 | 305 | 120 | 0.4 | -9.0 | 0 |
| kaza_g5p | Artvin | 8 | 2022 | 273 | 102 | 0.4 | -8.8 | 0 |
| kaza_g5p | Niğde | 51 | 2018 | 251 | 90 | 0.4 | -8.7 | 0 |
| kaza_g5p | Ordu | 52 | 2019 | 146 | 335 | 2.3 | 8.6 | 0 |
| kaza_g5p | Edirne | 22 | 2019 | 120 | 293 | 2.4 | 8.5 | 0 |
| kaza_g5p | Isparta | 32 | 2019 | 123 | 291 | 2.4 | 8.3 | 0 |
| kaza_g5p | Afyonkarahisar | 3 | 2019 | 180 | 374 | 2.1 | 8.2 | 0 |
| kaza_g5p | Isparta | 32 | 2018 | 290 | 123 | 0.4 | -8.2 | 0 |
| kaza_g5p | Siirt | 56 | 2019 | 28 | 129 | 4.6 | 8.1 | 0 |
| kaza_g5p | Aksaray | 68 | 2018 | 325 | 151 | 0.5 | -8.0 | 0 |
| kaza_g5p | Rize | 53 | 2018 | 176 | 57 | 0.3 | -7.8 | 0 |
| kaza_g5p | Rize | 53 | 2019 | 57 | 176 | 3.1 | 7.8 | 0 |
| kaza_g5p | Aksaray | 68 | 2019 | 151 | 321 | 2.1 | 7.8 | 0 |
| kaza_g5p | Giresun | 28 | 2018 | 226 | 90 | 0.4 | -7.7 | 0 |
| kaza_g5p | Yozgat | 66 | 2018 | 250 | 109 | 0.4 | -7.4 | 0 |
| kaza_g5p | Ardahan | 75 | 2019 | 95 | 17 | 0.2 | -7.4 | 0 |
| kaza_g5p | Bingöl | 12 | 2018 | 121 | 32 | 0.3 | -7.2 | 0 |
| kaza_g5p | Giresun | 28 | 2019 | 90 | 217 | 2.4 | 7.2 | 0 |
| kaza_g5p | Tokat | 60 | 2018 | 247 | 111 | 0.5 | -7.2 | 0 |
| kaza_g5p | Erzurum | 25 | 2019 | 103 | 229 | 2.2 | 6.9 | 0 |
| kaza_g5p | Yozgat | 66 | 2019 | 109 | 230 | 2.1 | 6.6 | 0 |
| kaza_g5p | Kastamonu | 37 | 2019 | 104 | 217 | 2.1 | 6.3 | 0 |
| kaza_g5p | Mardin | 47 | 2017 | 49 | 134 | 2.7 | 6.3 | 0 |
| kaza_g5p | Kastamonu | 37 | 2018 | 212 | 104 | 0.5 | -6.1 | 0 |
| kaza_g5p | Çankırı | 18 | 2018 | 145 | 61 | 0.4 | -5.9 | 0 |
| kaza_g5p | Sinop | 57 | 2018 | 86 | 27 | 0.3 | -5.6 | 0 |
| kaza_g5p | Erzincan | 24 | 2018 | 115 | 45 | 0.4 | -5.5 | 0 |
| kaza_g5p | Erzincan | 24 | 2020 | 63 | 138 | 2.2 | 5.3 | 0 |
| kaza_g5p | Mardin | 47 | 2018 | 134 | 60 | 0.5 | -5.3 | 0 |
| kaza_g5p | Şırnak | 73 | 2017 | 22 | 72 | 3.3 | 5.2 | 0 |
| kaza_g5p | Artvin | 8 | 2018 | 132 | 64 | 0.5 | -4.9 | 0 |
| kaza_g5p | Ardahan | 75 | 2018 | 38 | 95 | 2.5 | 4.9 | 0 |
| kaza_g5p | Bingöl | 12 | 2019 | 32 | 83 | 2.6 | 4.8 | 0 |
| kaza_g5p | Bitlis | 13 | 2019 | 8 | 37 | 4.6 | 4.3 | 0 |
| kaza_g5p | Muş | 49 | 2019 | 21 | 60 | 2.9 | 4.3 | 0 |
| kaza_g5p | Ardahan | 75 | 2017 | 10 | 38 | 3.8 | 4.0 | 0 |
| kaza_g5p | Muş | 49 | 2017 | 15 | 42 | 2.8 | 3.6 | 0 |
| kaza_g5p | Hakkari | 30 | 2019 | 13 | 37 | 2.9 | 3.4 | 0 |
| kaza_g5p | Sinop | 57 | 2019 | 27 | 58 | 2.1 | 3.4 | 0 |
| kaza_g5p | Hakkari | 30 | 2017 | 11 | 33 | 3.0 | 3.3 | 0 |
| kaza_g5p | Siirt | 56 | 2018 | 59 | 28 | 0.5 | -3.3 | 0 |
| kaza_g5p | Hakkari | 30 | 2018 | 33 | 13 | 0.4 | -2.9 | 0 |
| kaza_g5p | Muş | 49 | 2018 | 42 | 21 | 0.5 | -2.6 | 0 |
| olum | Kahramanmaraş | 46 | 2023 | 18 | 61 | 3.4 | 4.8 | 1 |
| olum | Hatay | 31 | 2023 | 23 | 57 | 2.5 | 3.8 | 1 |
| olum | Kahramanmaraş | 46 | 2024 | 61 | 30 | 0.5 | -3.2 | 1 |
| olum | Osmaniye | 80 | 2021 | 2 | 12 | 6.0 | 2.7 | 1 |
| olum | Adıyaman | 2 | 2019 | 13 | 4 | 0.3 | -2.2 | 1 |
| olum | Kahramanmaraş | 46 | 2019 | 18 | 7 | 0.4 | -2.2 | 1 |
| olum | Adıyaman | 2 | 2023 | 3 | 11 | 3.7 | 2.1 | 1 |
| olum | Kahramanmaraş | 46 | 2017 | 9 | 20 | 2.2 | 2.0 | 1 |
| olum | Şanlıurfa | 63 | 2022 | 7 | 17 | 2.4 | 2.0 | 1 |
| olum | Kahramanmaraş | 46 | 2020 | 7 | 16 | 2.3 | 1.9 | 1 |
| olum | Elazığ | 23 | 2017 | 9 | 18 | 2.0 | 1.7 | 1 |
| olum | Adıyaman | 2 | 2018 | 6 | 13 | 2.2 | 1.6 | 1 |
| olum | Osmaniye | 80 | 2022 | 12 | 6 | 0.5 | -1.4 | 1 |
| olum | Bartın | 74 | 2022 | 3 | 48 | 16.0 | 6.3 | 0 |
| olum | Bartın | 74 | 2023 | 48 | 5 | 0.1 | -5.9 | 0 |
| olum | Şırnak | 73 | 2018 | 24 | 7 | 0.3 | -3.1 | 0 |
| olum | Ordu | 52 | 2021 | 14 | 2 | 0.1 | -3.0 | 0 |
| olum | Karabük | 78 | 2019 | 14 | 2 | 0.1 | -3.0 | 0 |
| olum | Balıkesir | 10 | 2025 | 47 | 23 | 0.5 | -2.9 | 0 |
| olum | Ordu | 52 | 2025 | 5 | 19 | 3.8 | 2.9 | 0 |
| olum | Samsun | 55 | 2019 | 19 | 5 | 0.3 | -2.9 | 0 |
| olum | Siirt | 56 | 2017 | 18 | 5 | 0.3 | -2.7 | 0 |
| olum | Sivas | 58 | 2022 | 9 | 25 | 2.8 | 2.7 | 0 |
| olum | Sivas | 58 | 2023 | 25 | 9 | 0.4 | -2.7 | 0 |
| olum | Şırnak | 73 | 2020 | 8 | 22 | 2.8 | 2.6 | 0 |
| olum | Artvin | 8 | 2022 | 11 | 2 | 0.2 | -2.5 | 0 |
| olum | Balıkesir | 10 | 2017 | 12 | 28 | 2.3 | 2.5 | 0 |
| olum | Ordu | 52 | 2022 | 2 | 11 | 5.5 | 2.5 | 0 |
| olum | Tokat | 60 | 2021 | 3 | 13 | 4.3 | 2.5 | 0 |
| olum | Trabzon | 61 | 2018 | 10 | 25 | 2.5 | 2.5 | 0 |
| olum | Eskişehir | 26 | 2025 | 18 | 36 | 2.0 | 2.4 | 0 |
| olum | Kütahya | 43 | 2021 | 5 | 16 | 3.2 | 2.4 | 0 |
| olum | Sakarya | 54 | 2020 | 6 | 18 | 3.0 | 2.4 | 0 |
| olum | Kırşehir | 40 | 2018 | 10 | 2 | 0.2 | -2.3 | 0 |
| olum | Tekirdağ | 59 | 2021 | 16 | 32 | 2.0 | 2.3 | 0 |
| olum | Yozgat | 66 | 2019 | 2 | 10 | 5.0 | 2.3 | 0 |
| olum | Karaman | 70 | 2024 | 12 | 3 | 0.2 | -2.3 | 0 |
| olum | Çorum | 19 | 2023 | 5 | 15 | 3.0 | 2.2 | 0 |
| olum | Manisa | 45 | 2020 | 13 | 27 | 2.1 | 2.2 | 0 |
| olum | Samsun | 55 | 2020 | 5 | 15 | 3.0 | 2.2 | 0 |
| olum | Tokat | 60 | 2022 | 13 | 4 | 0.3 | -2.2 | 0 |
| olum | Şırnak | 73 | 2017 | 11 | 24 | 2.2 | 2.2 | 0 |
| olum | Afyonkarahisar | 3 | 2021 | 16 | 6 | 0.4 | -2.1 | 0 |
| olum | Artvin | 8 | 2021 | 3 | 11 | 3.7 | 2.1 | 0 |
| olum | Denizli | 20 | 2022 | 13 | 26 | 2.0 | 2.1 | 0 |
| olum | Isparta | 32 | 2023 | 5 | 14 | 2.8 | 2.1 | 0 |
| olum | Manisa | 45 | 2019 | 26 | 13 | 0.5 | -2.1 | 0 |
| olum | Nevşehir | 50 | 2025 | 5 | 14 | 2.8 | 2.1 | 0 |
| olum | Van | 65 | 2017 | 5 | 14 | 2.8 | 2.1 | 0 |
| olum | Burdur | 15 | 2025 | 12 | 4 | 0.3 | -2.0 | 0 |
| olum | Trabzon | 61 | 2021 | 17 | 7 | 0.4 | -2.0 | 0 |
| olum | Kastamonu | 37 | 2021 | 3 | 10 | 3.3 | 1.9 | 0 |
| olum | Niğde | 51 | 2020 | 10 | 3 | 0.3 | -1.9 | 0 |
| olum | Isparta | 32 | 2024 | 14 | 6 | 0.4 | -1.8 | 0 |
| olum | Kırklareli | 39 | 2023 | 8 | 17 | 2.1 | 1.8 | 0 |
| olum | Karabük | 78 | 2018 | 6 | 14 | 2.3 | 1.8 | 0 |
| olum | Burdur | 15 | 2024 | 5 | 12 | 2.4 | 1.7 | 0 |
| olum | Nevşehir | 50 | 2024 | 12 | 5 | 0.4 | -1.7 | 0 |
| olum | Aksaray | 68 | 2023 | 7 | 15 | 2.1 | 1.7 | 0 |
| olum | Karaman | 70 | 2023 | 5 | 12 | 2.4 | 1.7 | 0 |
| olum | Afyonkarahisar | 3 | 2023 | 4 | 10 | 2.5 | 1.6 | 0 |
| olum | Niğde | 51 | 2018 | 13 | 6 | 0.5 | -1.6 | 0 |
| olum | Ordu | 52 | 2018 | 10 | 4 | 0.4 | -1.6 | 0 |
| olum | Batman | 72 | 2018 | 4 | 10 | 2.5 | 1.6 | 0 |
| olum | Erzurum | 25 | 2025 | 7 | 14 | 2.0 | 1.5 | 0 |
| olum | Kırklareli | 39 | 2021 | 5 | 11 | 2.2 | 1.5 | 0 |
| olum | Ordu | 52 | 2020 | 7 | 14 | 2.0 | 1.5 | 0 |
| olum | Van | 65 | 2018 | 14 | 7 | 0.5 | -1.5 | 0 |
| olum | Bolu | 14 | 2017 | 6 | 12 | 2.0 | 1.4 | 0 |
| olum | Çanakkale | 17 | 2022 | 12 | 6 | 0.5 | -1.4 | 0 |
| olum | Nevşehir | 50 | 2023 | 6 | 12 | 2.0 | 1.4 | 0 |
| olum | Uşak | 64 | 2025 | 6 | 12 | 2.0 | 1.4 | 0 |
| olum | Kırşehir | 40 | 2017 | 5 | 10 | 2.0 | 1.3 | 0 |
| ruhsat_daire | Hatay | 31 | 2024 | 3,970 | 34,671 | 8.7 | 156.2 | 1 |
| ruhsat_daire | Malatya | 44 | 2025 | 15,291 | 46,503 | 3.0 | 125.6 | 1 |
| ruhsat_daire | Adana | 1 | 2018 | 34,618 | 10,553 | 0.3 | -113.2 | 1 |
| ruhsat_daire | Kahramanmaraş | 46 | 2025 | 20,289 | 49,538 | 2.4 | 110.7 | 1 |
| ruhsat_daire | Adıyaman | 2 | 2023 | 4,914 | 19,205 | 3.9 | 92.0 | 1 |
| ruhsat_daire | Kahramanmaraş | 46 | 2018 | 20,761 | 7,296 | 0.3 | -80.4 | 1 |
| ruhsat_daire | Diyarbakır | 21 | 2025 | 12,440 | 28,718 | 2.3 | 80.2 | 1 |
| ruhsat_daire | Diyarbakır | 21 | 2019 | 12,210 | 2,710 | 0.2 | -77.8 | 1 |
| ruhsat_daire | Şanlıurfa | 63 | 2018 | 25,358 | 12,632 | 0.5 | -65.3 | 1 |
| ruhsat_daire | Kahramanmaraş | 46 | 2024 | 9,317 | 20,289 | 2.2 | 63.8 | 1 |
| ruhsat_daire | Diyarbakır | 21 | 2020 | 2,710 | 9,323 | 3.4 | 60.3 | 1 |
| ruhsat_daire | Osmaniye | 80 | 2024 | 2,477 | 8,759 | 3.5 | 59.3 | 1 |
| ruhsat_daire | Osmaniye | 80 | 2019 | 5,479 | 1,542 | 0.3 | -47.0 | 1 |
| ruhsat_daire | Elazığ | 23 | 2017 | 5,051 | 10,693 | 2.1 | 45.0 | 1 |
| ruhsat_daire | Malatya | 44 | 2018 | 9,609 | 4,346 | 0.5 | -44.6 | 1 |
| ruhsat_daire | Hatay | 31 | 2023 | 8,064 | 3,970 | 0.5 | -37.3 | 1 |
| ruhsat_daire | Adıyaman | 2 | 2020 | 2,783 | 5,743 | 2.1 | 32.1 | 1 |
| ruhsat_daire | Osmaniye | 80 | 2020 | 1,542 | 3,917 | 2.5 | 32.1 | 1 |
| ruhsat_daire | İstanbul | 34 | 2018 | 275,803 | 84,464 | 0.3 | -318.8 | 0 |
| ruhsat_daire | Ankara | 6 | 2018 | 104,102 | 35,084 | 0.3 | -185.0 | 0 |
| ruhsat_daire | Bursa | 16 | 2018 | 74,262 | 22,469 | 0.3 | -166.5 | 0 |
| ruhsat_daire | Samsun | 55 | 2018 | 37,855 | 9,323 | 0.2 | -131.4 | 0 |
| ruhsat_daire | İzmir | 35 | 2019 | 44,176 | 13,179 | 0.3 | -129.4 | 0 |
| ruhsat_daire | Antalya | 7 | 2018 | 54,502 | 22,449 | 0.4 | -115.5 | 0 |
| ruhsat_daire | Mersin | 33 | 2018 | 37,935 | 12,751 | 0.3 | -111.9 | 0 |
| ruhsat_daire | Kayseri | 38 | 2022 | 23,464 | 5,729 | 0.2 | -103.8 | 0 |
| ruhsat_daire | Ankara | 6 | 2019 | 35,084 | 14,523 | 0.4 | -92.3 | 0 |
| ruhsat_daire | Kocaeli | 41 | 2019 | 22,974 | 7,232 | 0.3 | -90.6 | 0 |
| ruhsat_daire | Denizli | 20 | 2018 | 23,662 | 8,933 | 0.4 | -81.6 | 0 |
| ruhsat_daire | Samsun | 55 | 2017 | 18,501 | 37,855 | 2.0 | 81.5 | 0 |
| ruhsat_daire | Tekirdağ | 59 | 2019 | 16,080 | 4,531 | 0.3 | -80.4 | 0 |
| ruhsat_daire | Afyonkarahisar | 3 | 2018 | 19,216 | 6,413 | 0.3 | -80.0 | 0 |
| ruhsat_daire | Bursa | 16 | 2019 | 22,469 | 8,419 | 0.4 | -79.9 | 0 |
| ruhsat_daire | Kayseri | 38 | 2018 | 25,543 | 10,757 | 0.4 | -77.6 | 0 |
| ruhsat_daire | Aydın | 9 | 2019 | 15,283 | 4,518 | 0.3 | -76.5 | 0 |
| ruhsat_daire | Mersin | 33 | 2019 | 12,751 | 3,230 | 0.2 | -75.3 | 0 |
| ruhsat_daire | Mardin | 47 | 2023 | 4,893 | 15,190 | 3.1 | 72.7 | 0 |
| ruhsat_daire | Aksaray | 68 | 2018 | 12,562 | 3,391 | 0.3 | -72.6 | 0 |
| ruhsat_daire | Kayseri | 38 | 2017 | 11,659 | 25,543 | 2.2 | 72.0 | 0 |
| ruhsat_daire | Çanakkale | 17 | 2019 | 9,248 | 1,842 | 0.2 | -70.3 | 0 |
| ruhsat_daire | Mersin | 33 | 2020 | 3,230 | 11,618 | 3.6 | 68.8 | 0 |
| ruhsat_daire | Batman | 72 | 2020 | 1,759 | 8,439 | 4.8 | 66.1 | 0 |
| ruhsat_daire | Mardin | 47 | 2019 | 9,232 | 2,302 | 0.2 | -64.5 | 0 |
| ruhsat_daire | Antalya | 7 | 2020 | 11,221 | 23,130 | 2.1 | 64.3 | 0 |
| ruhsat_daire | Ordu | 52 | 2018 | 13,669 | 4,970 | 0.4 | -63.7 | 0 |
| ruhsat_daire | Afyonkarahisar | 3 | 2017 | 8,683 | 19,216 | 2.2 | 63.1 | 0 |
| ruhsat_daire | Antalya | 7 | 2019 | 22,449 | 11,221 | 0.5 | -61.2 | 0 |
| ruhsat_daire | Manisa | 45 | 2019 | 16,628 | 7,333 | 0.4 | -60.0 | 0 |
| ruhsat_daire | Kocaeli | 41 | 2020 | 7,232 | 16,015 | 2.2 | 57.6 | 0 |
| ruhsat_daire | Tokat | 60 | 2018 | 10,622 | 3,768 | 0.3 | -57.1 | 0 |
| ruhsat_daire | Bursa | 16 | 2020 | 8,419 | 17,354 | 2.1 | 55.7 | 0 |
| ruhsat_daire | Ordu | 52 | 2023 | 2,984 | 9,071 | 3.0 | 55.4 | 0 |
| ruhsat_daire | Kayseri | 38 | 2023 | 5,729 | 13,278 | 2.3 | 54.8 | 0 |
| ruhsat_daire | Aksaray | 68 | 2017 | 5,450 | 12,562 | 2.3 | 53.0 | 0 |
| ruhsat_daire | Kastamonu | 37 | 2019 | 6,853 | 1,921 | 0.3 | -52.7 | 0 |
| ruhsat_daire | Çorum | 19 | 2019 | 7,024 | 2,113 | 0.3 | -51.4 | 0 |
| ruhsat_daire | Karaman | 70 | 2020 | 952 | 4,881 | 5.1 | 51.4 | 0 |
| ruhsat_daire | Burdur | 15 | 2019 | 4,586 | 941 | 0.2 | -49.0 | 0 |
| ruhsat_daire | Şırnak | 73 | 2018 | 1,234 | 5,087 | 4.1 | 48.5 | 0 |
| ruhsat_daire | Uşak | 64 | 2020 | 1,671 | 5,829 | 3.5 | 48.0 | 0 |
| ruhsat_daire | Samsun | 55 | 2019 | 9,323 | 3,847 | 0.4 | -47.7 | 0 |
| ruhsat_daire | Niğde | 51 | 2019 | 5,322 | 1,473 | 0.3 | -46.7 | 0 |
| ruhsat_daire | Şırnak | 73 | 2022 | 4,615 | 1,094 | 0.2 | -46.6 | 0 |
| ruhsat_daire | Trabzon | 61 | 2019 | 8,131 | 3,186 | 0.4 | -46.5 | 0 |
| ruhsat_daire | Tokat | 60 | 2017 | 4,872 | 10,622 | 2.2 | 46.2 | 0 |
| ruhsat_daire | Kırklareli | 39 | 2019 | 5,948 | 1,946 | 0.3 | -45.0 | 0 |
| ruhsat_daire | Erzurum | 25 | 2022 | 8,878 | 3,857 | 0.4 | -44.5 | 0 |
| ruhsat_daire | Düzce | 81 | 2019 | 7,406 | 2,887 | 0.4 | -44.5 | 0 |
| ruhsat_daire | Samsun | 55 | 2020 | 3,847 | 8,710 | 2.3 | 43.4 | 0 |
| ruhsat_daire | Kütahya | 43 | 2019 | 5,177 | 1,620 | 0.3 | -43.1 | 0 |
| ruhsat_daire | Sakarya | 54 | 2019 | 10,801 | 5,346 | 0.5 | -42.9 | 0 |
| ruhsat_daire | Yalova | 77 | 2019 | 4,909 | 1,532 | 0.3 | -42.1 | 0 |
| ruhsat_daire | Eskişehir | 26 | 2019 | 9,748 | 4,797 | 0.5 | -41.1 | 0 |
| ruhsat_daire | Uşak | 64 | 2019 | 5,031 | 1,671 | 0.3 | -41.0 | 0 |
| ruhsat_daire | Bolu | 14 | 2018 | 7,614 | 3,364 | 0.4 | -40.6 | 0 |
| ruhsat_daire | Karabük | 78 | 2019 | 2,847 | 497 | 0.2 | -40.6 | 0 |
| ruhsat_daire | Aydın | 9 | 2020 | 4,518 | 9,281 | 2.0 | 40.5 | 0 |
| ruhsat_daire | Çankırı | 18 | 2019 | 2,552 | 383 | 0.1 | -40.0 | 0 |
| ruhsat_daire | Kütahya | 43 | 2025 | 3,587 | 7,851 | 2.2 | 39.9 | 0 |
| ruhsat_daire | Karaman | 70 | 2018 | 5,154 | 1,849 | 0.4 | -39.5 | 0 |
| ruhsat_daire | Amasya | 5 | 2019 | 3,708 | 1,038 | 0.3 | -38.8 | 0 |
| ruhsat_daire | Isparta | 32 | 2018 | 7,640 | 3,534 | 0.5 | -38.8 | 0 |
| ruhsat_daire | Sivas | 58 | 2019 | 5,429 | 2,127 | 0.4 | -38.0 | 0 |
| ruhsat_daire | Çanakkale | 17 | 2020 | 1,842 | 4,957 | 2.7 | 37.8 | 0 |
| ruhsat_daire | Edirne | 22 | 2019 | 5,359 | 2,128 | 0.4 | -37.3 | 0 |
| ruhsat_daire | Bolu | 14 | 2019 | 3,364 | 957 | 0.3 | -36.6 | 0 |
| ruhsat_daire | Afyonkarahisar | 3 | 2019 | 6,413 | 2,942 | 0.5 | -35.9 | 0 |
| ruhsat_daire | Karaman | 70 | 2021 | 4,881 | 1,946 | 0.4 | -35.5 | 0 |
| ruhsat_daire | Bartın | 74 | 2018 | 4,365 | 1,660 | 0.4 | -34.8 | 0 |
| ruhsat_daire | Kırşehir | 40 | 2020 | 905 | 3,066 | 3.4 | 34.3 | 0 |
| ruhsat_daire | Sivas | 58 | 2020 | 2,127 | 5,010 | 2.4 | 34.1 | 0 |
| ruhsat_daire | Sivas | 58 | 2023 | 3,443 | 6,911 | 2.0 | 34.1 | 0 |
| ruhsat_daire | Kırşehir | 40 | 2019 | 3,038 | 905 | 0.3 | -34.0 | 0 |
| ruhsat_daire | Mardin | 47 | 2020 | 2,302 | 5,219 | 2.3 | 33.6 | 0 |
| ruhsat_daire | Sinop | 57 | 2019 | 3,223 | 1,042 | 0.3 | -33.4 | 0 |
| ruhsat_daire | Isparta | 32 | 2020 | 1,651 | 4,149 | 2.5 | 32.8 | 0 |
| ruhsat_daire | Çorum | 19 | 2020 | 2,113 | 4,809 | 2.3 | 32.4 | 0 |
| ruhsat_daire | Giresun | 28 | 2020 | 2,835 | 5,854 | 2.1 | 32.4 | 0 |
| ruhsat_daire | Van | 65 | 2019 | 6,006 | 2,951 | 0.5 | -32.3 | 0 |
| ruhsat_daire | Yozgat | 66 | 2020 | 2,029 | 4,676 | 2.3 | 32.3 | 0 |
| ruhsat_daire | Bolu | 14 | 2020 | 957 | 2,959 | 3.1 | 32.0 | 0 |
| ruhsat_daire | Bingöl | 12 | 2020 | 1,293 | 3,442 | 2.7 | 31.2 | 0 |
| ruhsat_daire | Bingöl | 12 | 2022 | 2,697 | 895 | 0.3 | -30.1 | 0 |
| ruhsat_daire | Kütahya | 43 | 2020 | 1,620 | 3,793 | 2.3 | 29.5 | 0 |
| ruhsat_daire | Niğde | 51 | 2020 | 1,473 | 3,565 | 2.4 | 29.5 | 0 |
| ruhsat_daire | Siirt | 56 | 2020 | 1,315 | 3,280 | 2.5 | 29.0 | 0 |
| ruhsat_daire | Muş | 49 | 2025 | 1,612 | 3,727 | 2.3 | 28.9 | 0 |
| ruhsat_daire | Rize | 53 | 2023 | 1,571 | 3,638 | 2.3 | 28.6 | 0 |
| ruhsat_daire | Bilecik | 11 | 2019 | 2,555 | 904 | 0.3 | -28.1 | 0 |
| ruhsat_daire | Ağrı | 4 | 2020 | 1,439 | 3,354 | 2.3 | 27.7 | 0 |
| ruhsat_daire | Muş | 49 | 2019 | 2,112 | 674 | 0.3 | -27.2 | 0 |
| ruhsat_daire | Tokat | 60 | 2020 | 1,904 | 3,997 | 2.1 | 27.2 | 0 |
| ruhsat_daire | Yalova | 77 | 2020 | 1,532 | 3,450 | 2.2 | 27.2 | 0 |
| ruhsat_daire | Burdur | 15 | 2022 | 2,807 | 1,118 | 0.4 | -27.0 | 0 |
| ruhsat_daire | Burdur | 15 | 2025 | 1,364 | 3,124 | 2.3 | 26.3 | 0 |
| ruhsat_daire | Isparta | 32 | 2019 | 3,534 | 1,651 | 0.5 | -26.2 | 0 |
| ruhsat_daire | Ağrı | 4 | 2023 | 1,075 | 2,637 | 2.5 | 25.6 | 0 |
| ruhsat_daire | Bingöl | 12 | 2023 | 895 | 2,348 | 2.6 | 25.5 | 0 |
| ruhsat_daire | Amasya | 5 | 2020 | 1,038 | 2,561 | 2.5 | 25.4 | 0 |
| ruhsat_daire | Siirt | 56 | 2025 | 1,401 | 3,051 | 2.2 | 24.7 | 0 |
| ruhsat_daire | Burdur | 15 | 2020 | 941 | 2,324 | 2.5 | 24.2 | 0 |
| ruhsat_daire | Iğdır | 76 | 2025 | 1,482 | 3,096 | 2.1 | 23.9 | 0 |
| ruhsat_daire | Bingöl | 12 | 2019 | 2,638 | 1,293 | 0.5 | -21.5 | 0 |
| ruhsat_daire | Bilecik | 11 | 2020 | 904 | 2,071 | 2.3 | 21.4 | 0 |
| ruhsat_daire | Burdur | 15 | 2023 | 1,118 | 2,309 | 2.1 | 20.3 | 0 |
| ruhsat_daire | Sinop | 57 | 2020 | 1,042 | 2,093 | 2.0 | 18.8 | 0 |
| sig_ik | Hatay | 31 | 2023 | 82 | 28 | 0.3 | -5.1 | 1 |
| sig_ik | Hatay | 31 | 2018 | 106 | 51 | 0.5 | -4.4 | 1 |
| sig_ik | Kahramanmaraş | 46 | 2024 | 40 | 89 | 2.2 | 4.3 | 1 |
| sig_ik | Hatay | 31 | 2024 | 28 | 69 | 2.5 | 4.2 | 1 |
| sig_ik | Malatya | 44 | 2019 | 40 | 20 | 0.5 | -2.6 | 1 |
| sig_ik | Sakarya | 54 | 2017 | 36 | 94 | 2.6 | 5.1 | 0 |
| sig_ik | Samsun | 55 | 2017 | 32 | 88 | 2.8 | 5.1 | 0 |
| sig_ik | Zonguldak | 67 | 2020 | 92 | 41 | 0.5 | -4.4 | 0 |
| sig_ik | Denizli | 20 | 2023 | 67 | 30 | 0.5 | -3.8 | 0 |
| sig_ik | Ordu | 52 | 2017 | 30 | 68 | 2.3 | 3.8 | 0 |
| sig_ik | Van | 65 | 2020 | 54 | 25 | 0.5 | -3.3 | 0 |
| sig_ik | Uşak | 64 | 2020 | 38 | 15 | 0.4 | -3.2 | 0 |
| sig_ik | Van | 65 | 2017 | 25 | 52 | 2.1 | 3.1 | 0 |
| sig_ik | Sivas | 58 | 2023 | 35 | 16 | 0.5 | -2.7 | 0 |
| sig_ik | Trabzon | 61 | 2022 | 16 | 35 | 2.2 | 2.7 | 0 |
| sig_ik | Düzce | 81 | 2025 | 38 | 18 | 0.5 | -2.7 | 0 |
| sig_ik | Kırklareli | 39 | 2017 | 37 | 18 | 0.5 | -2.6 | 0 |
| sig_ik | Muğla | 48 | 2024 | 17 | 36 | 2.1 | 2.6 | 0 |

## 7. Sınıflama izleme (Tablo 1.11 inşaat satırları)

2025 tablosu NACE Rev.2.1'e geçmiştir; 41. bölümün adı değişmiştir. `insaat_*` değişkenlerinde 2024→2025 tanım kırılması olabilir (resmî eşleme tablosuyla doğrulanmalı).

| yil | kontrol | detay |
|---|---|---|
| 2016 | NACE sınıflaması: 88 bölüm; inşaat satırları | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2016 | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | NACE=286068 il tablosu=286068 |
| 2016 | NACE tablosu genel toplamı = il tablosu Toplam [olum] | NACE=1405 il tablosu=1405 |
| 2017 | NACE sınıflaması: 88 bölüm; inşaat satırları | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2017 | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | NACE=359653 il tablosu=359653 |
| 2017 | NACE tablosu genel toplamı = il tablosu Toplam [olum] | NACE=1633 il tablosu=1633 |
| 2018 | NACE sınıflaması: 88 bölüm; inşaat satırları | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2018 | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | NACE=430985 il tablosu=430985 |
| 2018 | NACE tablosu genel toplamı = il tablosu Toplam [olum] | NACE=1541 il tablosu=1541 |
| 2019 | NACE sınıflaması: 88 bölüm; inşaat satırları | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2019 | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | NACE=422463 il tablosu=422463 |
| 2019 | NACE tablosu genel toplamı = il tablosu Toplam [olum] | NACE=1147 il tablosu=1147 |
| 2020 | NACE sınıflaması: 88 bölüm; inşaat satırları | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2020 | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | NACE=384262 il tablosu=384262 |
| 2020 | NACE tablosu genel toplamı = il tablosu Toplam [olum] | NACE=1231 il tablosu=1231 |
| 2021 | NACE sınıflaması: 88 bölüm; inşaat satırları | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2021 | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | NACE=511084 il tablosu=511084 |
| 2021 | NACE tablosu genel toplamı = il tablosu Toplam [olum] | NACE=1382 il tablosu=1382 |
| 2022 | NACE sınıflaması: 88 bölüm; inşaat satırları | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2022 | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | NACE=588823 il tablosu=588823 |
| 2022 | NACE tablosu genel toplamı = il tablosu Toplam [olum] | NACE=1517 il tablosu=1517 |
| 2023 | NACE sınıflaması: 88 bölüm; inşaat satırları | 41 Bina inşaatı | 42 Bina dışı yapıların inşaatı | 43 Özel inşaat faaliyetleri |
| 2023 | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | NACE=681401 il tablosu=681401 |
| 2023 | NACE tablosu genel toplamı = il tablosu Toplam [olum] | NACE=1966 il tablosu=1966 |
| 2024 | NACE sınıflaması: 88 bölüm; inşaat satırları | 41 Bina inşaatı | 42 Bina dışı yapıların inşaatı | 43 Özel inşaat faaliyetleri |
| 2024 | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | NACE=733646 il tablosu=733646 |
| 2024 | NACE tablosu genel toplamı = il tablosu Toplam [olum] | NACE=1897 il tablosu=1897 |
| 2025 | NACE sınıflaması: 87 bölüm; inşaat satırları | 41 İkamet amaçlı olan ve ikamet amaçlı olmayan binaların inşaat | 42 Bina dışı yapıların inşaatı | 43 Özel inşaat faaliyetleri |
| 2025 | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | NACE=766039 il tablosu=766039 |
| 2025 | NACE tablosu genel toplamı = il tablosu Toplam [olum] | NACE=1931 il tablosu=1931 |

## 8. Ayrıştırma kontrol kaydının tamamı

<details><summary>Aç</summary>

| yil | tablo | sinif | kontrol | sonuc | detay |
|---|---|---|---|---|---|
| 2016 | Tablo 3.2 | KONTROL | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2016 | Tablo 3.2 | KONTROL | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=241115 + ile atanmamış=0 ; toplam=241115 |
| 2016 | Tablo 3.2 | KONTROL | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=44953 + ile atanmamış=0 ; toplam=44953 |
| 2016 | Tablo 3.2 | KONTROL | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=286068 + ile atanmamış=0 ; toplam=286068 |
| 2016 | Tablo 3.2 | KONTROL | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=422 + ile atanmamış=175 ; toplam=597 |
| 2016 | Tablo 3.2 | BİLGİ | ile atanmamış hacim [mh] | BİLGİ | 175 (29.31%) — Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2016 | Tablo 3.2 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2016 | Tablo 3.19 | KONTROL | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2016 | Tablo 3.19 | KONTROL | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1369 + ile atanmamış=0 ; toplam=1369 |
| 2016 | Tablo 3.19 | KONTROL | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=36 + ile atanmamış=0 ; toplam=36 |
| 2016 | Tablo 3.19 | KONTROL | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1405 + ile atanmamış=0 ; toplam=1405 |
| 2016 | Tablo 3.19 | KONTROL | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2016 | Tablo 3.19 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2016 | Tablo 3.6 | KONTROL | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2016 | Tablo 3.6 | KONTROL | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=3453702 + ile atanmamış=0 ; toplam=3453702 |
| 2016 | Tablo 3.6 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2016 | Tablo 3.11 | KONTROL | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T) | GEÇTİ |  |
| 2016 | Tablo 3.11 | KONTROL | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=4447 + ile atanmamış=0 ; toplam=4447 |
| 2016 | Tablo 3.11 | KONTROL | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=195 + ile atanmamış=0 ; toplam=195 |
| 2016 | Tablo 3.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2016 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=1749240 genel=1749240 |
| 2016 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=13775188 genel=13775188 |
| 2016 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1887099 genel=1887099 |
| 2016 | TABLO-1.11 | KONTROL | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [] |
| 2016 | TABLO-1.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2016 | TABLO-1.11 | BİLGİ | tablo dipnotları | BİLGİ | Not: Faaliyet gruplarının ingilizceleri ekte yer almaktadır. |
| 2016 | TABLO-1.11 | BİLGİ | NACE sınıflaması: 88 bölüm; inşaat satırları | BİLGİ | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2016 | Tablo 3.1 | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | GEÇTİ | NACE=286068 il tablosu=286068 |
| 2016 | Tablo 3.18 | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [olum] | GEÇTİ | NACE=1405 il tablosu=1405 |
| 2017 | Tablo 3.1.5 (4a) | KONTROL | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2017 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=300769 + ile atanmamış=1 ; toplam=300770 |
| 2017 | Tablo 3.1.5 (4a) | BİLGİ | ile atanmamış hacim [kaza_e] | BİLGİ | 1 (0.00%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=58881 + ile atanmamış=2 ; toplam=58883 |
| 2017 | Tablo 3.1.5 (4a) | BİLGİ | ile atanmamış hacim [kaza_k] | BİLGİ | 2 (0.00%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=359650 + ile atanmamış=3 ; toplam=359653 |
| 2017 | Tablo 3.1.5 (4a) | BİLGİ | ile atanmamış hacim [kaza] | BİLGİ | 3 (0.00%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=518 + ile atanmamış=173 ; toplam=691 |
| 2017 | Tablo 3.1.5 (4a) | BİLGİ | ile atanmamış hacim [mh] | BİLGİ | 173 (25.04%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2017 | Tablo 3.1.6 (4a) | KONTROL | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2017 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1604 + ile atanmamış=0 ; toplam=1604 |
| 2017 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=29 + ile atanmamış=0 ; toplam=29 |
| 2017 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1633 + ile atanmamış=0 ; toplam=1633 |
| 2017 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2017 | Tablo 3.1.6 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2017 | Tablo 3.1.7 (4a) | KONTROL | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2017 | Tablo 3.1.7 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=3996873 + ile atanmamış=0 ; toplam=3996873 |
| 2017 | Tablo 3.1.7 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2017 | Tablo 3.1.33 (4a) | KONTROL | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T) | GEÇTİ |  |
| 2017 | Tablo 3.1.33 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3987 + ile atanmamış=0 ; toplam=3987 |
| 2017 | Tablo 3.1.33 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=239 + ile atanmamış=0 ; toplam=239 |
| 2017 | Tablo 3.1.33 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2017 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=1874682 genel=1874682 |
| 2017 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=14477817 genel=14477817 |
| 2017 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=2083438 genel=2083438 |
| 2017 | TABLO-1.11 | KONTROL | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: ['Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar'] |
| 2017 | TABLO-1.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2017 | TABLO-1.11 | BİLGİ | tablo dipnotları | BİLGİ | Not: Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: See Appendix for the english name of branch of activities |
| 2017 | TABLO-1.11 | BİLGİ | NACE sınıflaması: 88 bölüm; inşaat satırları | BİLGİ | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2017 | Tablo 3.1.1 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | GEÇTİ | NACE=359653 il tablosu=359653 |
| 2017 | Tablo 3.1.2 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [olum] | GEÇTİ | NACE=1633 il tablosu=1633 |
| 2018 | Tablo 3.1.4 (4a) | KONTROL | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2018 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=354308 + ile atanmamış=0 ; toplam=354308 |
| 2018 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=76677 + ile atanmamış=0 ; toplam=76677 |
| 2018 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=430985 + ile atanmamış=0 ; toplam=430985 |
| 2018 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=746 + ile atanmamış=298 ; toplam=1044 |
| 2018 | Tablo 3.1.4 (4a) | BİLGİ | ile atanmamış hacim [mh] | BİLGİ | 298 (28.54%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2018 | Tablo 3.1.4 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2018 | Tablo 3.1.5 (4a) | KONTROL | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2018 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1495 + ile atanmamış=0 ; toplam=1495 |
| 2018 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=46 + ile atanmamış=0 ; toplam=46 |
| 2018 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1541 + ile atanmamış=0 ; toplam=1541 |
| 2018 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2018 | Tablo 3.1.5 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2018 | Tablo 3.1.6 (4a) | KONTROL | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2018 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=2488001 + ile atanmamış=0 ; toplam=2488001 |
| 2018 | Tablo 3.1.6 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2018 | Tablo 3.1.32 (4a) | KONTROL | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T) | GEÇTİ |  |
| 2018 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3773 + ile atanmamış=0 ; toplam=3773 |
| 2018 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=294 + ile atanmamış=0 ; toplam=294 |
| 2018 | Tablo 3.1.32 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2018 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=1879771 genel=1879771 |
| 2018 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=14229170 genel=14229170 |
| 2018 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1601184 genel=1601184 |
| 2018 | TABLO-1.11 | KONTROL | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2018 | TABLO-1.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2018 | TABLO-1.11 | BİLGİ | tablo dipnotları | BİLGİ | Not: Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: See Appendix for the english name of branch of activities |
| 2018 | TABLO-1.11 | BİLGİ | NACE sınıflaması: 88 bölüm; inşaat satırları | BİLGİ | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2018 | Tablo 3.1.1 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | GEÇTİ | NACE=430985 il tablosu=430985 |
| 2018 | Tablo 3.1.2 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [olum] | GEÇTİ | NACE=1541 il tablosu=1541 |
| 2019 | Tablo 3.1.4 (4a) | KONTROL | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2019 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=337108 + ile atanmamış=0 ; toplam=337108 |
| 2019 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=85355 + ile atanmamış=0 ; toplam=85355 |
| 2019 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=422463 + ile atanmamış=0 ; toplam=422463 |
| 2019 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=907 + ile atanmamış=181 ; toplam=1088 |
| 2019 | Tablo 3.1.4 (4a) | BİLGİ | ile atanmamış hacim [mh] | BİLGİ | 181 (16.64%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2019 | Tablo 3.1.4 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2019 | Tablo 3.1.5 (4a) | KONTROL | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2019 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1126 + ile atanmamış=0 ; toplam=1126 |
| 2019 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=21 + ile atanmamış=0 ; toplam=21 |
| 2019 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1147 + ile atanmamış=0 ; toplam=1147 |
| 2019 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2019 | Tablo 3.1.5 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2019 | Tablo 3.1.6 (4a) | KONTROL | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2019 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=3627934 + ile atanmamış=0 ; toplam=3627934 |
| 2019 | Tablo 3.1.6 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2019 | Tablo 3.1.32 (4a) | KONTROL | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T) | GEÇTİ |  |
| 2019 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=4318 + ile atanmamış=0 ; toplam=4318 |
| 2019 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=346 + ile atanmamış=0 ; toplam=346 |
| 2019 | Tablo 3.1.32 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2019 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=1891512 genel=1891512 |
| 2019 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=14314313 genel=14314313 |
| 2019 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1294788 genel=1294788 |
| 2019 | TABLO-1.11 | KONTROL | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2019 | TABLO-1.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2019 | TABLO-1.11 | BİLGİ | tablo dipnotları | BİLGİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2019 | TABLO-1.11 | BİLGİ | NACE sınıflaması: 88 bölüm; inşaat satırları | BİLGİ | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2019 | Tablo 3.1.1 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | GEÇTİ | NACE=422463 il tablosu=422463 |
| 2019 | Tablo 3.1.2 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [olum] | GEÇTİ | NACE=1147 il tablosu=1147 |
| 2020 | Tablo 3.1.4 (4a) | KONTROL | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2020 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=314897 + ile atanmamış=0 ; toplam=314897 |
| 2020 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=69365 + ile atanmamış=0 ; toplam=69365 |
| 2020 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=384262 + ile atanmamış=0 ; toplam=384262 |
| 2020 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=757 + ile atanmamış=151 ; toplam=908 |
| 2020 | Tablo 3.1.4 (4a) | BİLGİ | ile atanmamış hacim [mh] | BİLGİ | 151 (16.63%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2020 | Tablo 3.1.4 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2020 | Tablo 3.1.5 (4a) | KONTROL | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2020 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1197 + ile atanmamış=0 ; toplam=1197 |
| 2020 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=34 + ile atanmamış=0 ; toplam=34 |
| 2020 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1231 + ile atanmamış=0 ; toplam=1231 |
| 2020 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=5 + ile atanmamış=0 ; toplam=5 |
| 2020 | Tablo 3.1.5 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2020 | Tablo 3.1.6 (4a) | KONTROL | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2020 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=3492824 + ile atanmamış=0 ; toplam=3492824 |
| 2020 | Tablo 3.1.6 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2020 | Tablo 3.1.32 (4a) | KONTROL | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T) | GEÇTİ |  |
| 2020 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3183 + ile atanmamış=0 ; toplam=3183 |
| 2020 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=164 + ile atanmamış=0 ; toplam=164 |
| 2020 | Tablo 3.1.32 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2020 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=1960911 genel=1960911 |
| 2020 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=15203423 genel=15203423 |
| 2020 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1587666 genel=1587666 |
| 2020 | TABLO-1.11 | KONTROL | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2020 | TABLO-1.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2020 | TABLO-1.11 | BİLGİ | tablo dipnotları | BİLGİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2020 | TABLO-1.11 | BİLGİ | NACE sınıflaması: 88 bölüm; inşaat satırları | BİLGİ | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2020 | Tablo 3.1.1 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | GEÇTİ | NACE=384262 il tablosu=384262 |
| 2020 | Tablo 3.1.2 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [olum] | GEÇTİ | NACE=1231 il tablosu=1231 |
| 2021 | Tablo 3.1.4 (4a) | KONTROL | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2021 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=417078 + ile atanmamış=0 ; toplam=417078 |
| 2021 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=94006 + ile atanmamış=0 ; toplam=94006 |
| 2021 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=511084 + ile atanmamış=0 ; toplam=511084 |
| 2021 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=1038 + ile atanmamış=169 ; toplam=1207 |
| 2021 | Tablo 3.1.4 (4a) | BİLGİ | ile atanmamış hacim [mh] | BİLGİ | 169 (14.00%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2021 | Tablo 3.1.4 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2021 | Tablo 3.1.5 (4a) | KONTROL | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2021 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1350 + ile atanmamış=0 ; toplam=1350 |
| 2021 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=32 + ile atanmamış=0 ; toplam=32 |
| 2021 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1382 + ile atanmamış=0 ; toplam=1382 |
| 2021 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=35 + ile atanmamış=0 ; toplam=35 |
| 2021 | Tablo 3.1.5 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2021 | Tablo 3.1.6 (4a) | KONTROL | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2021 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=4650312 + ile atanmamış=0 ; toplam=4650312 |
| 2021 | Tablo 3.1.6 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2021 | Tablo 3.1.32 (4a) | KONTROL | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T) | GEÇTİ |  |
| 2021 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3123 + ile atanmamış=0 ; toplam=3123 |
| 2021 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=148 + ile atanmamış=0 ; toplam=148 |
| 2021 | Tablo 3.1.32 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2021 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=2087692 genel=2087692 |
| 2021 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=16169679 genel=16169679 |
| 2021 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1630678 genel=1630678 |
| 2021 | TABLO-1.11 | KONTROL | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2021 | TABLO-1.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2021 | TABLO-1.11 | BİLGİ | tablo dipnotları | BİLGİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2021 | TABLO-1.11 | BİLGİ | NACE sınıflaması: 88 bölüm; inşaat satırları | BİLGİ | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2021 | Tablo 3.1.1 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | GEÇTİ | NACE=511084 il tablosu=511084 |
| 2021 | Tablo 3.1.2 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [olum] | GEÇTİ | NACE=1382 il tablosu=1382 |
| 2022 | Tablo 3.1.4 (4a) | KONTROL | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2022 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=465769 + ile atanmamış=0 ; toplam=465769 |
| 2022 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=123054 + ile atanmamış=0 ; toplam=123054 |
| 2022 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=588823 + ile atanmamış=0 ; toplam=588823 |
| 2022 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=861 + ile atanmamış=92 ; toplam=953 |
| 2022 | Tablo 3.1.4 (4a) | BİLGİ | ile atanmamış hacim [mh] | BİLGİ | 92 (9.65%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2022 | Tablo 3.1.4 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2022 | Tablo 3.1.5 (4a) | KONTROL | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2022 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1478 + ile atanmamış=0 ; toplam=1478 |
| 2022 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=39 + ile atanmamış=0 ; toplam=39 |
| 2022 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1517 + ile atanmamış=0 ; toplam=1517 |
| 2022 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=8 + ile atanmamış=0 ; toplam=8 |
| 2022 | Tablo 3.1.5 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2022 | Tablo 3.1.6 (4a) | KONTROL | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2022 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=4808409 + ile atanmamış=0 ; toplam=4808409 |
| 2022 | Tablo 3.1.6 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2022 | Tablo 3.1.32 (4a) | KONTROL | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T) | GEÇTİ |  |
| 2022 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=4085 + ile atanmamış=0 ; toplam=4085 |
| 2022 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=161 + ile atanmamış=0 ; toplam=161 |
| 2022 | Tablo 3.1.32 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2022 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=2189841 genel=2189841 |
| 2022 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=17332991 genel=17332991 |
| 2022 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1808486 genel=1808486 |
| 2022 | TABLO-1.11 | KONTROL | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2022 | TABLO-1.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2022 | TABLO-1.11 | BİLGİ | tablo dipnotları | BİLGİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2022 | TABLO-1.11 | BİLGİ | NACE sınıflaması: 88 bölüm; inşaat satırları | BİLGİ | 41 Bina İnşaatı | 42 Bina Dışı Yapıların İnşaatı | 43 Özel İnşaat Faaliyetleri |
| 2022 | Tablo 3.1.1 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | GEÇTİ | NACE=588823 il tablosu=588823 |
| 2022 | Tablo 3.1.2 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [olum] | GEÇTİ | NACE=1517 il tablosu=1517 |
| 2023 | Tablo 3.1.4 (4a) | KONTROL | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2023 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=529770 + ile atanmamış=0 ; toplam=529770 |
| 2023 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=151631 + ile atanmamış=0 ; toplam=151631 |
| 2023 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=681401 + ile atanmamış=0 ; toplam=681401 |
| 2023 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=769 + ile atanmamış=176 ; toplam=945 |
| 2023 | Tablo 3.1.4 (4a) | BİLGİ | ile atanmamış hacim [mh] | BİLGİ | 176 (18.62%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2023 | Tablo 3.1.4 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2023 | Tablo 3.1.5 (4a) | KONTROL | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2023 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1907 + ile atanmamış=0 ; toplam=1907 |
| 2023 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=59 + ile atanmamış=0 ; toplam=59 |
| 2023 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1966 + ile atanmamış=0 ; toplam=1966 |
| 2023 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2023 | Tablo 3.1.5 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2023 | Tablo 3.1.6 (4a) | KONTROL | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2023 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=4817279 + ile atanmamış=0 ; toplam=4817279 |
| 2023 | Tablo 3.1.6 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2023 | Tablo 3.1.32 (4a) | KONTROL | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T) | GEÇTİ |  |
| 2023 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3358 + ile atanmamış=0 ; toplam=3358 |
| 2023 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=146 + ile atanmamış=0 ; toplam=146 |
| 2023 | Tablo 3.1.32 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2023 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=2179123 genel=2179123 |
| 2023 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=16406420 genel=16406420 |
| 2023 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1928297 genel=1928297 |
| 2023 | TABLO-1.11 | KONTROL | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2023 | TABLO-1.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2023 | TABLO-1.11 | BİLGİ | tablo dipnotları | BİLGİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2023 | TABLO-1.11 | BİLGİ | NACE sınıflaması: 88 bölüm; inşaat satırları | BİLGİ | 41 Bina inşaatı | 42 Bina dışı yapıların inşaatı | 43 Özel inşaat faaliyetleri |
| 2023 | Tablo 3.1.1 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | GEÇTİ | NACE=681401 il tablosu=681401 |
| 2023 | Tablo 3.1.2 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [olum] | GEÇTİ | NACE=1966 il tablosu=1966 |
| 2024 | Tablo 3.1.4 (4a) | KONTROL | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2024 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=556930 + ile atanmamış=0 ; toplam=556930 |
| 2024 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=176716 + ile atanmamış=0 ; toplam=176716 |
| 2024 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=733646 + ile atanmamış=0 ; toplam=733646 |
| 2024 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=772 + ile atanmamış=116 ; toplam=888 |
| 2024 | Tablo 3.1.4 (4a) | BİLGİ | ile atanmamış hacim [mh] | BİLGİ | 116 (13.06%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2024 | Tablo 3.1.4 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2024 | Tablo 3.1.5 (4a) | KONTROL | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2024 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1843 + ile atanmamış=0 ; toplam=1843 |
| 2024 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=54 + ile atanmamış=0 ; toplam=54 |
| 2024 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1897 + ile atanmamış=0 ; toplam=1897 |
| 2024 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=3 + ile atanmamış=0 ; toplam=3 |
| 2024 | Tablo 3.1.5 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2024 | Tablo 3.1.6 (4a) | KONTROL | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2024 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=4775544 + ile atanmamış=0 ; toplam=4775544 |
| 2024 | Tablo 3.1.6 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2024 | Tablo 3.1.32 (4a) | KONTROL | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T) | GEÇTİ |  |
| 2024 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3626 + ile atanmamış=0 ; toplam=3626 |
| 2024 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=155 + ile atanmamış=0 ; toplam=155 |
| 2024 | Tablo 3.1.32 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2024 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=2241896 genel=2241896 |
| 2024 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=16602868 genel=16602868 |
| 2024 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1991728 genel=1991728 |
| 2024 | TABLO-1.11 | KONTROL | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2024 | TABLO-1.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2024 | TABLO-1.11 | BİLGİ | tablo dipnotları | BİLGİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2024 | TABLO-1.11 | BİLGİ | NACE sınıflaması: 88 bölüm; inşaat satırları | BİLGİ | 41 Bina inşaatı | 42 Bina dışı yapıların inşaatı | 43 Özel inşaat faaliyetleri |
| 2024 | Tablo 3.1.1 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | GEÇTİ | NACE=733646 il tablosu=733646 |
| 2024 | Tablo 3.1.2 (4a)  | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [olum] | GEÇTİ | NACE=1897 il tablosu=1897 |
| 2025 | Tablo 3.1.4 (4a) | KONTROL | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2025 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=566278 + ile atanmamış=0 ; toplam=566278 |
| 2025 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=199761 + ile atanmamış=0 ; toplam=199761 |
| 2025 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=766039 + ile atanmamış=0 ; toplam=766039 |
| 2025 | Tablo 3.1.4 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=815 + ile atanmamış=101 ; toplam=916 |
| 2025 | Tablo 3.1.4 (4a) | BİLGİ | ile atanmamış hacim [mh] | BİLGİ | 101 (11.03%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2025 | Tablo 3.1.4 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2025 | Tablo 3.1.5 (4a) | KONTROL | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2025 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1864 + ile atanmamış=0 ; toplam=1864 |
| 2025 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=67 + ile atanmamış=0 ; toplam=67 |
| 2025 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1931 + ile atanmamış=0 ; toplam=1931 |
| 2025 | Tablo 3.1.5 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2025 | Tablo 3.1.5 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2025 | Tablo 3.1.6 (4a) | KONTROL | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2025 | Tablo 3.1.6 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=4639930 + ile atanmamış=0 ; toplam=4639930 |
| 2025 | Tablo 3.1.6 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2025 | Tablo 3.1.32 (4a) | KONTROL | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T) | GEÇTİ |  |
| 2025 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3372 + ile atanmamış=0 ; toplam=3372 |
| 2025 | Tablo 3.1.32 (4a) | KONTROL | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=165 + ile atanmamış=0 ; toplam=165 |
| 2025 | Tablo 3.1.32 (4a) | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2025 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=2303874 genel=2303874 |
| 2025 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=16943851 genel=16943851 |
| 2025 | TABLO-1.11 | KONTROL | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=2126760 genel=2126760 |
| 2025 | TABLO-1.11 | KONTROL | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 87 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2025 | TABLO-1.11 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2025 | TABLO-1.11 | BİLGİ | tablo dipnotları | BİLGİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2025 | TABLO-1.11 | BİLGİ | NACE sınıflaması: 87 bölüm; inşaat satırları | BİLGİ | 41 İkamet amaçlı olan ve ikamet amaçlı olmayan binaların inşaat | 42 Bina dışı yapıların inşaatı | 43 Özel inşaat faaliyetleri |
| 2025 | Tablo 3.1.1 (4a) | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [kaza] | GEÇTİ | NACE=766039 il tablosu=766039 |
| 2025 | Tablo 3.1.2 (4a)  | KONTROL | NACE tablosu genel toplamı = il tablosu Toplam [olum] | GEÇTİ | NACE=1931 il tablosu=1931 |
| 2016 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [isyeri_t110] | GEÇTİ | Σil=1749240 + ile atanmamış=0 ; toplam=1749240 |
| 2016 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [sigortali_t110] | GEÇTİ | Σil=13415843 + ile atanmamış=0 ; toplam=13415843 |
| 2017 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [isyeri_t110] | GEÇTİ | Σil=1874682 + ile atanmamış=0 ; toplam=1874682 |
| 2017 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [sigortali_t110] | GEÇTİ | Σil=14477817 + ile atanmamış=0 ; toplam=14477817 |
| 2018 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [isyeri_t110] | GEÇTİ | Σil=1879771 + ile atanmamış=0 ; toplam=1879771 |
| 2018 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [sigortali_t110] | GEÇTİ | Σil=14229170 + ile atanmamış=0 ; toplam=14229170 |
| 2019 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [isyeri_t110] | GEÇTİ | Σil=1891512 + ile atanmamış=0 ; toplam=1891512 |
| 2019 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [sigortali_t110] | GEÇTİ | Σil=14314313 + ile atanmamış=0 ; toplam=14314313 |
| 2020 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [isyeri_t110] | GEÇTİ | Σil=1960911 + ile atanmamış=0 ; toplam=1960911 |
| 2020 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [sigortali_t110] | GEÇTİ | Σil=15203423 + ile atanmamış=0 ; toplam=15203423 |
| 2021 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [isyeri_t110] | GEÇTİ | Σil=2087692 + ile atanmamış=0 ; toplam=2087692 |
| 2021 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [sigortali_t110] | GEÇTİ | Σil=16169679 + ile atanmamış=0 ; toplam=16169679 |
| 2022 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [isyeri_t110] | GEÇTİ | Σil=2189841 + ile atanmamış=0 ; toplam=2189841 |
| 2022 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [sigortali_t110] | GEÇTİ | Σil=17332991 + ile atanmamış=0 ; toplam=17332991 |
| 2023 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [isyeri_t110] | GEÇTİ | Σil=2179123 + ile atanmamış=0 ; toplam=2179123 |
| 2023 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [sigortali_t110] | GEÇTİ | Σil=16406420 + ile atanmamış=0 ; toplam=16406420 |
| 2024 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [isyeri_t110] | GEÇTİ | Σil=2241896 + ile atanmamış=0 ; toplam=2241896 |
| 2024 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [sigortali_t110] | GEÇTİ | Σil=16602868 + ile atanmamış=0 ; toplam=16602868 |
| 2025 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [isyeri_t110] | GEÇTİ | Σil=2303874 + ile atanmamış=0 ; toplam=2303874 |
| 2025 | TABLO-1.10 (2025 yıllığı) | KONTROL | Σ il + ile atanmamış = Toplam [sigortali_t110] | GEÇTİ | Σil=16943851 + ile atanmamış=0 ; toplam=16943851 |
| 2025 | TABLO-1.10 | KONTROL | il hücrelerinde boş (None) yok | GEÇTİ |  |
| 2016 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | sigortalı revizyonu | BİLGİ | 81 ilde fark; Σ fark=-359345; en büyük: 6:-131277, 34:-72061, 35:-10525, 65:-7832, 63:-6624 |
| 2016 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | işyeri revizyonu | BİLGİ | 0 ilde fark; Σ fark=0; maks |fark|=0 |
| 2017 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | sigortalı revizyonu | BİLGİ | fark yok |
| 2017 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | işyeri revizyonu | BİLGİ | 0 ilde fark; Σ fark=0; maks |fark|=0 |
| 2018 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | sigortalı revizyonu | BİLGİ | 2 ilde fark; Σ fark=0; en büyük: 12:-2, 13:2 |
| 2018 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | işyeri revizyonu | BİLGİ | 0 ilde fark; Σ fark=0; maks |fark|=0 |
| 2019 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | sigortalı revizyonu | BİLGİ | fark yok |
| 2019 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | işyeri revizyonu | BİLGİ | 0 ilde fark; Σ fark=0; maks |fark|=0 |
| 2019 | Tablo 1.10 vs 1.11 | KONTROL | sigortalı iki tabloda aynı (2019+) | GEÇTİ |  |
| 2020 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | sigortalı revizyonu | BİLGİ | fark yok |
| 2020 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | işyeri revizyonu | BİLGİ | 0 ilde fark; Σ fark=0; maks |fark|=0 |
| 2020 | Tablo 1.10 vs 1.11 | KONTROL | sigortalı iki tabloda aynı (2019+) | GEÇTİ |  |
| 2021 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | sigortalı revizyonu | BİLGİ | fark yok |
| 2021 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | işyeri revizyonu | BİLGİ | 0 ilde fark; Σ fark=0; maks |fark|=0 |
| 2021 | Tablo 1.10 vs 1.11 | KONTROL | sigortalı iki tabloda aynı (2019+) | GEÇTİ |  |
| 2022 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | sigortalı revizyonu | BİLGİ | fark yok |
| 2022 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | işyeri revizyonu | BİLGİ | 0 ilde fark; Σ fark=0; maks |fark|=0 |
| 2022 | Tablo 1.10 vs 1.11 | KONTROL | sigortalı iki tabloda aynı (2019+) | GEÇTİ |  |
| 2023 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | sigortalı revizyonu | BİLGİ | fark yok |
| 2023 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | işyeri revizyonu | BİLGİ | 31 ilde fark; Σ fark=0; maks |fark|=217 |
| 2023 | Tablo 1.10 vs 1.11 | KONTROL | sigortalı iki tabloda aynı (2019+) | GEÇTİ |  |
| 2024 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | sigortalı revizyonu | BİLGİ | fark yok |
| 2024 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | işyeri revizyonu | BİLGİ | 0 ilde fark; Σ fark=0; maks |fark|=0 |
| 2024 | Tablo 1.10 vs 1.11 | KONTROL | sigortalı iki tabloda aynı (2019+) | GEÇTİ |  |
| 2025 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | sigortalı revizyonu | BİLGİ | fark yok |
| 2025 | Tablo 1.10 (revize) − Tablo 1.11 (yıllık) | BİLGİ | işyeri revizyonu | BİLGİ | 0 ilde fark; Σ fark=0; maks |fark|=0 |
| 2025 | Tablo 1.10 vs 1.11 | KONTROL | sigortalı iki tabloda aynı (2019+) | GEÇTİ |  |
| 0 | Eurostat | KONTROL | kapsam [nufus_1ocak] | GEÇTİ | 81 il tam yıllar: 2001–2025 |
| 0 | Eurostat | KONTROL | kapsam [gsyh_milyon_tl] | GEÇTİ | 81 il tam yıllar: 2000–2024 |
| 0 | Eurostat | KONTROL | kapsam [gsyh_kisi_pps] | GEÇTİ | 81 il tam yıllar: 2000–2024 |
| 2022 | TÜİK iç göç | KONTROL | dosya yılı = dipnot yılı | GEÇTİ | TÜİK, İç Göç İstatistikleri, 2022 |
| 2022 | TÜİK iç göç | KONTROL | Σ il = Toplam [nufus_yilsonu_tuik] | GEÇTİ | Σil=85279553 toplam=85279553 |
| 2022 | TÜİK iç göç | KONTROL | Σ il = Toplam [aldigi_goc] | GEÇTİ | Σil=2791156 toplam=2791156 |
| 2022 | TÜİK iç göç | KONTROL | Σ il = Toplam [verdigi_goc] | GEÇTİ | Σil=2791156 toplam=2791156 |
| 2022 | TÜİK iç göç | KONTROL | Σ il = Toplam [net_goc] | GEÇTİ | Σil=0 toplam=0 |
| 2022 | TÜİK iç göç | KONTROL | aldığı − verdiği = net | GEÇTİ |  |
| 2023 | TÜİK iç göç | KONTROL | dosya yılı = dipnot yılı | GEÇTİ | TÜİK, İç Göç İstatistikleri, 2023 |
| 2023 | TÜİK iç göç | KONTROL | Σ il = Toplam [nufus_yilsonu_tuik] | GEÇTİ | Σil=85372377 toplam=85372377 |
| 2023 | TÜİK iç göç | KONTROL | Σ il = Toplam [aldigi_goc] | GEÇTİ | Σil=3450953 toplam=3450953 |
| 2023 | TÜİK iç göç | KONTROL | Σ il = Toplam [verdigi_goc] | GEÇTİ | Σil=3450953 toplam=3450953 |
| 2023 | TÜİK iç göç | KONTROL | Σ il = Toplam [net_goc] | GEÇTİ | Σil=0 toplam=0 |
| 2023 | TÜİK iç göç | KONTROL | aldığı − verdiği = net | GEÇTİ |  |
| 2024 | TÜİK iç göç | KONTROL | dosya yılı = dipnot yılı | GEÇTİ | TÜİK, İç Göç İstatistikleri, 2024 |
| 2024 | TÜİK iç göç | KONTROL | Σ il = Toplam [nufus_yilsonu_tuik] | GEÇTİ | Σil=85664944 toplam=85664944 |
| 2024 | TÜİK iç göç | KONTROL | Σ il = Toplam [aldigi_goc] | GEÇTİ | Σil=2682673 toplam=2682673 |
| 2024 | TÜİK iç göç | KONTROL | Σ il = Toplam [verdigi_goc] | GEÇTİ | Σil=2682673 toplam=2682673 |
| 2024 | TÜİK iç göç | KONTROL | Σ il = Toplam [net_goc] | GEÇTİ | Σil=0 toplam=0 |
| 2024 | TÜİK iç göç | KONTROL | aldığı − verdiği = net | GEÇTİ |  |
| 2025 | TÜİK iç göç | KONTROL | dosya yılı = dipnot yılı | GEÇTİ | TÜİK, İç Göç İstatistikleri, 2025 |
| 2025 | TÜİK iç göç | KONTROL | Σ il = Toplam [nufus_yilsonu_tuik] | GEÇTİ | Σil=86092168 toplam=86092168 |
| 2025 | TÜİK iç göç | KONTROL | Σ il = Toplam [aldigi_goc] | GEÇTİ | Σil=2475019 toplam=2475019 |
| 2025 | TÜİK iç göç | KONTROL | Σ il = Toplam [verdigi_goc] | GEÇTİ | Σil=2475019 toplam=2475019 |
| 2025 | TÜİK iç göç | KONTROL | Σ il = Toplam [net_goc] | GEÇTİ | Σil=0 toplam=0 |
| 2025 | TÜİK iç göç | KONTROL | aldığı − verdiği = net | GEÇTİ |  |
| 0 | Nüfus | KONTROL | Eurostat(1 Ocak t+1) = TÜİK ADNKS(31 Aralık t), örtüşen il-yıllar | GEÇTİ | 243 il-yıl; maks fark=0 |
| 2010 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=909746 toplam=909746 |
| 2011 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=653419 toplam=653419 |
| 2012 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=773309 toplam=773309 |
| 2013 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=841996 toplam=841996 |
| 2014 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=1034911 toplam=1034911 |
| 2015 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=905722 toplam=905722 |
| 2016 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=1018082 toplam=1018082 |
| 2017 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=1419650 toplam=1419650 |
| 2018 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=687264 toplam=687264 |
| 2019 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=324915 toplam=324915 |
| 2020 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=563733 toplam=563733 |
| 2021 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=742364 toplam=742364 |
| 2022 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=721597 toplam=721597 |
| 2023 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=924822 toplam=924822 |
| 2024 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=853981 toplam=853981 |
| 2025 | TÜİK yapı izni | KONTROL | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=1191170 toplam=1191170 |
| 2010 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=430333 toplam=430333 |
| 2011 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=558988 toplam=558988 |
| 2012 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=557203 toplam=557203 |
| 2013 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=727956 toplam=727956 |
| 2014 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=780129 toplam=780129 |
| 2015 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=735673 toplam=735673 |
| 2016 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=759879 toplam=759879 |
| 2017 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=837681 toplam=837681 |
| 2018 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=907604 toplam=907604 |
| 2019 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=750090 toplam=750090 |
| 2020 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=608658 toplam=608658 |
| 2021 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=636142 toplam=636142 |
| 2022 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=652023 toplam=652023 |
| 2023 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=539136 toplam=539136 |
| 2024 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=636001 toplam=636001 |
| 2025 | TÜİK yapı izni | KONTROL | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=692333 toplam=692333 |
| 0 | SBB hasar | KONTROL | Σ il = rapor toplamı [konut_acil_agir_yikik_2023] | GEÇTİ | Σ=518009 rapor=518009 |
| 0 | SBB hasar | KONTROL | Σ il = rapor toplamı [konut_orta_2023] | GEÇTİ | Σ=131577 rapor=131577 |
| 0 | SBB hasar | KONTROL | Σ il = rapor toplamı [konut_az_2023] | GEÇTİ | Σ=1279727 rapor=1279727 |
| 0 | SBB hasar | KONTROL | Σ il = rapor toplamı [toplam_bina_2023] | GEÇTİ | Σ=2618697 rapor=2618697 |
| 0 | SBB hasar | KONTROL | Σ il = rapor toplamı [konut_orta_ustu_2026] | GEÇTİ | Σ=632667 rapor=632667 |
| 0 | SBB hasar | KONTROL | Σ il = rapor toplamı [kura_konut_2026] | GEÇTİ | Σ=433667 rapor=433667 |
| 0 | SBB hasar | KONTROL | Σ il = rapor toplamı [kura_isyeri_2026] | GEÇTİ | Σ=21690 rapor=21690 |
| 0 | SBB hasar | KONTROL | hasar sütunları tam olarak deprem11 illerinde dolu | GEÇTİ |  |
| 0 | SBB hasar | KONTROL | kura çekilen deprem11 dışı iller birinci halka komşu | GEÇTİ | [12, 38, 58, 62] |

</details>
