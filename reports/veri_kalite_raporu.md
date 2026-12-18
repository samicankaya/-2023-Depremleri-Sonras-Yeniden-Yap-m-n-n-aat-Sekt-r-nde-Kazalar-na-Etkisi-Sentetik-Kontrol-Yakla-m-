# Veri kalite raporu — il × yıl paneli

Üretim: 2026-12-18 14:51 · Kod sürümü: 0.1.0 · git: `commit yok+değişiklik`

Çıktı: `data/processed/panel_il_yil.csv` — 810 satır × 55 sütun. SHA-256: `de9ca820cd87e2e6…`

## 1. Özet

- Ayrıştırma kontrolleri: **326 / 326 geçti**
- Panel kontrolleri (ZORUNLU): **15 / 15 geçti**
- İnsan incelemesi gereken aykırı sıçrama: **46**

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
| ZORUNLU | 0 < sigortali/nufus < 1 | GEÇTİ | aralık 0.040–0.304 |
| ZORUNLU | OHAL ili sayısı = 11 | GEÇTİ |  |
| ZORUNLU | ayrıştırma kontrollerinin tamamı geçti | GEÇTİ | 0 başarısız |
| ZORUNLU | nufus beklenen yıllarda (2016–2025) tam | GEÇTİ | eksik=0 |
| ZORUNLU | ruhsat_daire beklenen yıllarda (2016–2025) tam | GEÇTİ | eksik=0 |
| ZORUNLU | gsyh_kisi_pps beklenen yıllarda (2016–2024) tam | GEÇTİ | eksik=0 |
| ZORUNLU | net_goc_hizi beklenen yıllarda (2022–2025) tam | GEÇTİ | eksik=0 |
| UYARI | il düzeyi yıl-yıl ≥2× / ≤½ sıçramalar (insan incelemesi) | GEÇTİ | 46 işaret |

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

| yil | kaza | kaza_g5p | olum | sig_ik | gig_gun | sigortali | insaat_sigortali | nufus | kaza_100k | olum_100k | insaat_payi_% |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2016 | 286,068 | 100,519 | 1,405 | 4,447 | 3,453,702 | 13,775,188 | 1,887,099 | 79,814,871.0 | 2,076.7 | 10.2 | 13.7 |
| 2017 | 359,650 | 118,410 | 1,633 | 3,987 | 3,996,873 | 14,477,817 | 2,083,438 | 80,810,525.0 | 2,484.1 | 11.3 | 14.4 |
| 2018 | 430,985 | 56,975 | 1,541 | 3,773 | 2,488,001 | 14,229,170 | 1,601,184 | 82,003,882.0 | 3,028.9 | 10.8 | 11.3 |
| 2019 | 422,463 | 112,802 | 1,147 | 4,318 | 3,627,934 | 14,314,313 | 1,294,788 | 83,154,997.0 | 2,951.3 | 8.0 | 9.0 |
| 2020 | 384,262 | 113,368 | 1,231 | 3,183 | 3,492,824 | 15,203,423 | 1,587,666 | 83,614,362.0 | 2,527.5 | 8.1 | 10.4 |
| 2021 | 511,084 | 151,180 | 1,382 | 3,123 | 4,650,312 | 16,169,679 | 1,630,678 | 84,680,273.0 | 3,160.8 | 8.5 | 10.1 |
| 2022 | 588,823 | 162,842 | 1,517 | 4,085 | 4,808,409 | 17,332,991 | 1,808,486 | 85,279,553.0 | 3,397.1 | 8.8 | 10.4 |
| 2023 | 681,401 | 166,870 | 1,966 | 3,358 | 4,817,279 | 16,406,420 | 1,928,297 | 85,372,377.0 | 4,153.3 | 12.0 | 11.8 |
| 2024 | 733,646 | 168,654 | 1,897 | 3,626 | 4,775,544 | 16,602,868 | 1,991,728 | 85,664,944.0 | 4,418.8 | 11.4 | 12.0 |
| 2025 | 766,039 | 168,607 | 1,931 | 3,372 | 4,639,930 | 16,943,851 | 2,126,760 | 86,092,168.0 | 4,521.0 | 11.4 | 12.6 |

## 5. OHAL illeri vs diğer iller

| grup | yil | kaza | olum | kaza_g5p | sigortali | insaat_sigortali | kaza_100k | olum_100k | g5p_100k | insaat_payi_% |
|---|---|---|---|---|---|---|---|---|---|---|
| Diğer (70) | 2016 | 271,612 | 1,258 | 94,960 | 12,398,987 | 1,674,794 | 2,190.6 | 10.1 | 765.9 | 13.5 |
| Diğer (70) | 2017 | 339,985 | 1,425 | 111,553 | 12,966,328 | 1,846,997 | 2,622.1 | 11.0 | 860.3 | 14.2 |
| Diğer (70) | 2018 | 406,895 | 1,344 | 53,124 | 12,724,211 | 1,411,893 | 3,197.8 | 10.6 | 417.5 | 11.1 |
| Diğer (70) | 2019 | 397,905 | 1,005 | 105,629 | 12,811,863 | 1,148,478 | 3,105.8 | 7.8 | 824.5 | 9.0 |
| Diğer (70) | 2020 | 357,644 | 1,069 | 105,283 | 13,549,926 | 1,380,128 | 2,639.5 | 7.9 | 777.0 | 10.2 |
| Diğer (70) | 2021 | 474,413 | 1,192 | 140,213 | 14,395,899 | 1,419,708 | 3,295.5 | 8.3 | 974.0 | 9.9 |
| Diğer (70) | 2022 | 546,571 | 1,318 | 150,148 | 15,444,366 | 1,571,770 | 3,539.0 | 8.5 | 972.2 | 10.2 |
| Diğer (70) | 2023 | 633,887 | 1,647 | 154,240 | 14,584,903 | 1,605,940 | 4,346.2 | 11.3 | 1,057.5 | 11.0 |
| Diğer (70) | 2024 | 674,552 | 1,578 | 153,963 | 14,637,960 | 1,582,851 | 4,608.2 | 10.8 | 1,051.8 | 10.8 |
| Diğer (70) | 2025 | 701,975 | 1,612 | 152,708 | 14,895,482 | 1,688,060 | 4,712.7 | 10.8 | 1,025.2 | 11.3 |
| OHAL (11) | 2016 | 14,456 | 147 | 5,559 | 1,376,201 | 212,305 | 1,050.4 | 10.7 | 403.9 | 15.4 |
| OHAL (11) | 2017 | 19,665 | 208 | 6,857 | 1,511,489 | 236,441 | 1,301.0 | 13.8 | 453.7 | 15.6 |
| OHAL (11) | 2018 | 24,090 | 197 | 3,851 | 1,504,959 | 189,291 | 1,600.7 | 13.1 | 255.9 | 12.6 |
| OHAL (11) | 2019 | 24,558 | 142 | 7,173 | 1,502,450 | 146,310 | 1,634.5 | 9.5 | 477.4 | 9.7 |
| OHAL (11) | 2020 | 26,618 | 162 | 8,085 | 1,653,497 | 207,538 | 1,609.8 | 9.8 | 489.0 | 12.6 |
| OHAL (11) | 2021 | 36,671 | 190 | 10,967 | 1,773,780 | 210,970 | 2,067.4 | 10.7 | 618.3 | 11.9 |
| OHAL (11) | 2022 | 42,252 | 199 | 12,694 | 1,888,625 | 236,716 | 2,237.2 | 10.5 | 672.1 | 12.5 |
| OHAL (11) | 2023 | 47,514 | 319 | 12,630 | 1,821,517 | 322,357 | 2,608.5 | 17.5 | 693.4 | 17.7 |
| OHAL (11) | 2024 | 59,094 | 319 | 14,691 | 1,964,908 | 408,877 | 3,007.5 | 16.2 | 747.7 | 20.8 |
| OHAL (11) | 2025 | 64,064 | 319 | 15,899 | 2,048,369 | 438,700 | 3,127.6 | 15.6 | 776.2 | 21.4 |

## 6. Aykırı yıl-yıl sıçramalar (≥2× veya ≤½; taban: kaza≥50, sigortalı≥1000, ölüm≥10)

| degisken | il | plaka | yil | onceki | deger | kat | ohal |
|---|---|---|---|---|---|---|---|
| kaza | Adıyaman | 2 | 2024 | 1,209 | 2,663 | 2.2 | 1 |
| kaza | Ağrı | 4 | 2022 | 177 | 442 | 2.5 | 0 |
| kaza | Artvin | 8 | 2017 | 249 | 568 | 2.3 | 0 |
| kaza | Artvin | 8 | 2022 | 1,522 | 572 | 0.4 | 0 |
| kaza | Erzincan | 24 | 2017 | 177 | 356 | 2.0 | 0 |
| kaza | Hakkari | 30 | 2018 | 79 | 168 | 2.1 | 0 |
| kaza | Siirt | 56 | 2018 | 124 | 301 | 2.4 | 0 |
| kaza | Şırnak | 73 | 2017 | 117 | 300 | 2.6 | 0 |
| kaza | Ardahan | 75 | 2019 | 282 | 88 | 0.3 | 0 |
| kaza | Ardahan | 75 | 2020 | 88 | 26 | 0.3 | 0 |
| olum | Adıyaman | 2 | 2019 | 13 | 4 | 0.3 | 1 |
| olum | Afyonkarahisar | 3 | 2021 | 16 | 6 | 0.4 | 0 |
| olum | Artvin | 8 | 2022 | 11 | 2 | 0.2 | 0 |
| olum | Balıkesir | 10 | 2017 | 12 | 28 | 2.3 | 0 |
| olum | Balıkesir | 10 | 2025 | 47 | 23 | 0.5 | 0 |
| olum | Burdur | 15 | 2025 | 12 | 4 | 0.3 | 0 |
| olum | Çanakkale | 17 | 2022 | 12 | 6 | 0.5 | 0 |
| olum | Denizli | 20 | 2022 | 13 | 26 | 2.0 | 0 |
| olum | Eskişehir | 26 | 2025 | 18 | 36 | 2.0 | 0 |
| olum | Hatay | 31 | 2023 | 23 | 57 | 2.5 | 1 |
| olum | Isparta | 32 | 2024 | 14 | 6 | 0.4 | 0 |
| olum | Kırşehir | 40 | 2018 | 10 | 2 | 0.2 | 0 |
| olum | Manisa | 45 | 2019 | 26 | 13 | 0.5 | 0 |
| olum | Manisa | 45 | 2020 | 13 | 27 | 2.1 | 0 |
| olum | Kahramanmaraş | 46 | 2019 | 18 | 7 | 0.4 | 1 |
| olum | Kahramanmaraş | 46 | 2023 | 18 | 61 | 3.4 | 1 |
| olum | Kahramanmaraş | 46 | 2024 | 61 | 30 | 0.5 | 1 |
| olum | Nevşehir | 50 | 2024 | 12 | 5 | 0.4 | 0 |
| olum | Niğde | 51 | 2018 | 13 | 6 | 0.5 | 0 |
| olum | Niğde | 51 | 2020 | 10 | 3 | 0.3 | 0 |
| olum | Ordu | 52 | 2018 | 10 | 4 | 0.4 | 0 |
| olum | Ordu | 52 | 2021 | 14 | 2 | 0.1 | 0 |
| olum | Samsun | 55 | 2019 | 19 | 5 | 0.3 | 0 |
| olum | Siirt | 56 | 2017 | 18 | 5 | 0.3 | 0 |
| olum | Sivas | 58 | 2023 | 25 | 9 | 0.4 | 0 |
| olum | Tekirdağ | 59 | 2021 | 16 | 32 | 2.0 | 0 |
| olum | Tokat | 60 | 2022 | 13 | 4 | 0.3 | 0 |
| olum | Trabzon | 61 | 2018 | 10 | 25 | 2.5 | 0 |
| olum | Trabzon | 61 | 2021 | 17 | 7 | 0.4 | 0 |
| olum | Van | 65 | 2018 | 14 | 7 | 0.5 | 0 |
| olum | Karaman | 70 | 2024 | 12 | 3 | 0.2 | 0 |
| olum | Şırnak | 73 | 2017 | 11 | 24 | 2.2 | 0 |
| olum | Şırnak | 73 | 2018 | 24 | 7 | 0.3 | 0 |
| olum | Bartın | 74 | 2023 | 48 | 5 | 0.1 | 0 |
| olum | Karabük | 78 | 2019 | 14 | 2 | 0.1 | 0 |
| olum | Osmaniye | 80 | 2022 | 12 | 6 | 0.5 | 1 |

## 7. Ayrıştırma kontrol kaydının tamamı

<details><summary>Aç</summary>

| yil | tablo | kontrol | sonuc | detay |
|---|---|---|---|---|
| 2016 | Tablo 3.2 | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2016 | Tablo 3.2 | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=241115 + ile atanmamış=0 ; toplam=241115 |
| 2016 | Tablo 3.2 | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=44953 + ile atanmamış=0 ; toplam=44953 |
| 2016 | Tablo 3.2 | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=286068 + ile atanmamış=0 ; toplam=286068 |
| 2016 | Tablo 3.2 | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=422 + ile atanmamış=175 ; toplam=597 |
| 2016 | Tablo 3.2 | ile atanmamış hacim [mh] | GEÇTİ | 175 (29.31%) — Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2016 | Tablo 3.2 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2016 | Tablo 3.19 | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2016 | Tablo 3.19 | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1369 + ile atanmamış=0 ; toplam=1369 |
| 2016 | Tablo 3.19 | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=36 + ile atanmamış=0 ; toplam=36 |
| 2016 | Tablo 3.19 | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1405 + ile atanmamış=0 ; toplam=1405 |
| 2016 | Tablo 3.19 | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2016 | Tablo 3.19 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2016 | Tablo 3.6 | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2016 | Tablo 3.6 | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=3453702 + ile atanmamış=0 ; toplam=3453702 |
| 2016 | Tablo 3.6 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2016 | Tablo 3.11 | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam) | GEÇTİ |  |
| 2016 | Tablo 3.11 | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=4447 + ile atanmamış=0 ; toplam=4447 |
| 2016 | Tablo 3.11 | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=195 + ile atanmamış=0 ; toplam=195 |
| 2016 | Tablo 3.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2016 | TABLO-1.11 | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=1749240 genel=1749240 |
| 2016 | TABLO-1.11 | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=13775188 genel=13775188 |
| 2016 | TABLO-1.11 | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1887099 genel=1887099 |
| 2016 | TABLO-1.11 | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [] |
| 2016 | TABLO-1.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2016 | TABLO-1.11 | tablo dipnotları | GEÇTİ | Not: Faaliyet gruplarının ingilizceleri ekte yer almaktadır. |
| 2017 | Tablo 3.1.5 (4a) | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2017 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=300769 + ile atanmamış=1 ; toplam=300770 |
| 2017 | Tablo 3.1.5 (4a) | ile atanmamış hacim [kaza_e] | GEÇTİ | 1 (0.00%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=58881 + ile atanmamış=2 ; toplam=58883 |
| 2017 | Tablo 3.1.5 (4a) | ile atanmamış hacim [kaza_k] | GEÇTİ | 2 (0.00%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=359650 + ile atanmamış=3 ; toplam=359653 |
| 2017 | Tablo 3.1.5 (4a) | ile atanmamış hacim [kaza] | GEÇTİ | 3 (0.00%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=518 + ile atanmamış=173 ; toplam=691 |
| 2017 | Tablo 3.1.5 (4a) | ile atanmamış hacim [mh] | GEÇTİ | 173 (25.04%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2017 | Tablo 3.1.5 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2017 | Tablo 3.1.6 (4a) | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2017 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1604 + ile atanmamış=0 ; toplam=1604 |
| 2017 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=29 + ile atanmamış=0 ; toplam=29 |
| 2017 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1633 + ile atanmamış=0 ; toplam=1633 |
| 2017 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2017 | Tablo 3.1.6 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2017 | Tablo 3.1.7 (4a) | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2017 | Tablo 3.1.7 (4a) | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=3996873 + ile atanmamış=0 ; toplam=3996873 |
| 2017 | Tablo 3.1.7 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2017 | Tablo 3.1.33 (4a) | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam) | GEÇTİ |  |
| 2017 | Tablo 3.1.33 (4a) | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3987 + ile atanmamış=0 ; toplam=3987 |
| 2017 | Tablo 3.1.33 (4a) | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=239 + ile atanmamış=0 ; toplam=239 |
| 2017 | Tablo 3.1.33 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2017 | TABLO-1.11 | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=1874682 genel=1874682 |
| 2017 | TABLO-1.11 | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=14477817 genel=14477817 |
| 2017 | TABLO-1.11 | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=2083438 genel=2083438 |
| 2017 | TABLO-1.11 | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: ['Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar'] |
| 2017 | TABLO-1.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2017 | TABLO-1.11 | tablo dipnotları | GEÇTİ | Not: Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: See Appendix for the english name of branch of activities |
| 2018 | Tablo 3.1.4 (4a) | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2018 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=354308 + ile atanmamış=0 ; toplam=354308 |
| 2018 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=76677 + ile atanmamış=0 ; toplam=76677 |
| 2018 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=430985 + ile atanmamış=0 ; toplam=430985 |
| 2018 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=746 + ile atanmamış=298 ; toplam=1044 |
| 2018 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | GEÇTİ | 298 (28.54%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2018 | Tablo 3.1.4 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2018 | Tablo 3.1.5 (4a) | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2018 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1495 + ile atanmamış=0 ; toplam=1495 |
| 2018 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=46 + ile atanmamış=0 ; toplam=46 |
| 2018 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1541 + ile atanmamış=0 ; toplam=1541 |
| 2018 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2018 | Tablo 3.1.5 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2018 | Tablo 3.1.6 (4a) | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2018 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=2488001 + ile atanmamış=0 ; toplam=2488001 |
| 2018 | Tablo 3.1.6 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2018 | Tablo 3.1.32 (4a) | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam) | GEÇTİ |  |
| 2018 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3773 + ile atanmamış=0 ; toplam=3773 |
| 2018 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=294 + ile atanmamış=0 ; toplam=294 |
| 2018 | Tablo 3.1.32 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2018 | TABLO-1.11 | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=1879771 genel=1879771 |
| 2018 | TABLO-1.11 | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=14229170 genel=14229170 |
| 2018 | TABLO-1.11 | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1601184 genel=1601184 |
| 2018 | TABLO-1.11 | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2018 | TABLO-1.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2018 | TABLO-1.11 | tablo dipnotları | GEÇTİ | Not: Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: See Appendix for the english name of branch of activities |
| 2019 | Tablo 3.1.4 (4a) | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2019 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=337108 + ile atanmamış=0 ; toplam=337108 |
| 2019 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=85355 + ile atanmamış=0 ; toplam=85355 |
| 2019 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=422463 + ile atanmamış=0 ; toplam=422463 |
| 2019 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=907 + ile atanmamış=181 ; toplam=1088 |
| 2019 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | GEÇTİ | 181 (16.64%) — Bilinmeyen; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2019 | Tablo 3.1.4 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2019 | Tablo 3.1.5 (4a) | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2019 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1126 + ile atanmamış=0 ; toplam=1126 |
| 2019 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=21 + ile atanmamış=0 ; toplam=21 |
| 2019 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1147 + ile atanmamış=0 ; toplam=1147 |
| 2019 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2019 | Tablo 3.1.5 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2019 | Tablo 3.1.6 (4a) | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2019 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=3627934 + ile atanmamış=0 ; toplam=3627934 |
| 2019 | Tablo 3.1.6 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2019 | Tablo 3.1.32 (4a) | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam) | GEÇTİ |  |
| 2019 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=4318 + ile atanmamış=0 ; toplam=4318 |
| 2019 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=346 + ile atanmamış=0 ; toplam=346 |
| 2019 | Tablo 3.1.32 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2019 | TABLO-1.11 | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=1891512 genel=1891512 |
| 2019 | TABLO-1.11 | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=14314313 genel=14314313 |
| 2019 | TABLO-1.11 | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1294788 genel=1294788 |
| 2019 | TABLO-1.11 | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2019 | TABLO-1.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2019 | TABLO-1.11 | tablo dipnotları | GEÇTİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2020 | Tablo 3.1.4 (4a) | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2020 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=314897 + ile atanmamış=0 ; toplam=314897 |
| 2020 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=69365 + ile atanmamış=0 ; toplam=69365 |
| 2020 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=384262 + ile atanmamış=0 ; toplam=384262 |
| 2020 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=757 + ile atanmamış=151 ; toplam=908 |
| 2020 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | GEÇTİ | 151 (16.63%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2020 | Tablo 3.1.4 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2020 | Tablo 3.1.5 (4a) | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2020 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1197 + ile atanmamış=0 ; toplam=1197 |
| 2020 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=34 + ile atanmamış=0 ; toplam=34 |
| 2020 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1231 + ile atanmamış=0 ; toplam=1231 |
| 2020 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=5 + ile atanmamış=0 ; toplam=5 |
| 2020 | Tablo 3.1.5 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2020 | Tablo 3.1.6 (4a) | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2020 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=3492824 + ile atanmamış=0 ; toplam=3492824 |
| 2020 | Tablo 3.1.6 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2020 | Tablo 3.1.32 (4a) | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam) | GEÇTİ |  |
| 2020 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3183 + ile atanmamış=0 ; toplam=3183 |
| 2020 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=164 + ile atanmamış=0 ; toplam=164 |
| 2020 | Tablo 3.1.32 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2020 | TABLO-1.11 | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=1960911 genel=1960911 |
| 2020 | TABLO-1.11 | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=15203423 genel=15203423 |
| 2020 | TABLO-1.11 | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1587666 genel=1587666 |
| 2020 | TABLO-1.11 | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2020 | TABLO-1.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2020 | TABLO-1.11 | tablo dipnotları | GEÇTİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2021 | Tablo 3.1.4 (4a) | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2021 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=417078 + ile atanmamış=0 ; toplam=417078 |
| 2021 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=94006 + ile atanmamış=0 ; toplam=94006 |
| 2021 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=511084 + ile atanmamış=0 ; toplam=511084 |
| 2021 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=1038 + ile atanmamış=169 ; toplam=1207 |
| 2021 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | GEÇTİ | 169 (14.00%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2021 | Tablo 3.1.4 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2021 | Tablo 3.1.5 (4a) | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2021 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1350 + ile atanmamış=0 ; toplam=1350 |
| 2021 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=32 + ile atanmamış=0 ; toplam=32 |
| 2021 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1382 + ile atanmamış=0 ; toplam=1382 |
| 2021 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=35 + ile atanmamış=0 ; toplam=35 |
| 2021 | Tablo 3.1.5 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2021 | Tablo 3.1.6 (4a) | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2021 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=4650312 + ile atanmamış=0 ; toplam=4650312 |
| 2021 | Tablo 3.1.6 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2021 | Tablo 3.1.32 (4a) | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam) | GEÇTİ |  |
| 2021 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3123 + ile atanmamış=0 ; toplam=3123 |
| 2021 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=148 + ile atanmamış=0 ; toplam=148 |
| 2021 | Tablo 3.1.32 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2021 | TABLO-1.11 | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=2087692 genel=2087692 |
| 2021 | TABLO-1.11 | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=16169679 genel=16169679 |
| 2021 | TABLO-1.11 | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1630678 genel=1630678 |
| 2021 | TABLO-1.11 | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2021 | TABLO-1.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2021 | TABLO-1.11 | tablo dipnotları | GEÇTİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2022 | Tablo 3.1.4 (4a) | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2022 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=465769 + ile atanmamış=0 ; toplam=465769 |
| 2022 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=123054 + ile atanmamış=0 ; toplam=123054 |
| 2022 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=588823 + ile atanmamış=0 ; toplam=588823 |
| 2022 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=861 + ile atanmamış=92 ; toplam=953 |
| 2022 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | GEÇTİ | 92 (9.65%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2022 | Tablo 3.1.4 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2022 | Tablo 3.1.5 (4a) | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2022 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1478 + ile atanmamış=0 ; toplam=1478 |
| 2022 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=39 + ile atanmamış=0 ; toplam=39 |
| 2022 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1517 + ile atanmamış=0 ; toplam=1517 |
| 2022 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=8 + ile atanmamış=0 ; toplam=8 |
| 2022 | Tablo 3.1.5 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2022 | Tablo 3.1.6 (4a) | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2022 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=4808409 + ile atanmamış=0 ; toplam=4808409 |
| 2022 | Tablo 3.1.6 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2022 | Tablo 3.1.32 (4a) | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam) | GEÇTİ |  |
| 2022 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=4085 + ile atanmamış=0 ; toplam=4085 |
| 2022 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=161 + ile atanmamış=0 ; toplam=161 |
| 2022 | Tablo 3.1.32 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2022 | TABLO-1.11 | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=2189841 genel=2189841 |
| 2022 | TABLO-1.11 | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=17332991 genel=17332991 |
| 2022 | TABLO-1.11 | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1808486 genel=1808486 |
| 2022 | TABLO-1.11 | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2022 | TABLO-1.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2022 | TABLO-1.11 | tablo dipnotları | GEÇTİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2023 | Tablo 3.1.4 (4a) | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2023 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=529770 + ile atanmamış=0 ; toplam=529770 |
| 2023 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=151631 + ile atanmamış=0 ; toplam=151631 |
| 2023 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=681401 + ile atanmamış=0 ; toplam=681401 |
| 2023 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=769 + ile atanmamış=176 ; toplam=945 |
| 2023 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | GEÇTİ | 176 (18.62%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2023 | Tablo 3.1.4 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2023 | Tablo 3.1.5 (4a) | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2023 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1907 + ile atanmamış=0 ; toplam=1907 |
| 2023 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=59 + ile atanmamış=0 ; toplam=59 |
| 2023 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1966 + ile atanmamış=0 ; toplam=1966 |
| 2023 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2023 | Tablo 3.1.5 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2023 | Tablo 3.1.6 (4a) | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2023 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=4817279 + ile atanmamış=0 ; toplam=4817279 |
| 2023 | Tablo 3.1.6 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2023 | Tablo 3.1.32 (4a) | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam) | GEÇTİ |  |
| 2023 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3358 + ile atanmamış=0 ; toplam=3358 |
| 2023 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=146 + ile atanmamış=0 ; toplam=146 |
| 2023 | Tablo 3.1.32 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2023 | TABLO-1.11 | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=2179123 genel=2179123 |
| 2023 | TABLO-1.11 | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=16406420 genel=16406420 |
| 2023 | TABLO-1.11 | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1928297 genel=1928297 |
| 2023 | TABLO-1.11 | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2023 | TABLO-1.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2023 | TABLO-1.11 | tablo dipnotları | GEÇTİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2024 | Tablo 3.1.4 (4a) | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2024 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=556930 + ile atanmamış=0 ; toplam=556930 |
| 2024 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=176716 + ile atanmamış=0 ; toplam=176716 |
| 2024 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=733646 + ile atanmamış=0 ; toplam=733646 |
| 2024 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=772 + ile atanmamış=116 ; toplam=888 |
| 2024 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | GEÇTİ | 116 (13.06%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2024 | Tablo 3.1.4 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2024 | Tablo 3.1.5 (4a) | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2024 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1843 + ile atanmamış=0 ; toplam=1843 |
| 2024 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=54 + ile atanmamış=0 ; toplam=54 |
| 2024 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1897 + ile atanmamış=0 ; toplam=1897 |
| 2024 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=3 + ile atanmamış=0 ; toplam=3 |
| 2024 | Tablo 3.1.5 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2024 | Tablo 3.1.6 (4a) | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2024 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=4775544 + ile atanmamış=0 ; toplam=4775544 |
| 2024 | Tablo 3.1.6 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2024 | Tablo 3.1.32 (4a) | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam) | GEÇTİ |  |
| 2024 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3626 + ile atanmamış=0 ; toplam=3626 |
| 2024 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=155 + ile atanmamış=0 ; toplam=155 |
| 2024 | Tablo 3.1.32 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2024 | TABLO-1.11 | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=2241896 genel=2241896 |
| 2024 | TABLO-1.11 | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=16602868 genel=16602868 |
| 2024 | TABLO-1.11 | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=1991728 genel=1991728 |
| 2024 | TABLO-1.11 | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 88 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2024 | TABLO-1.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2024 | TABLO-1.11 | tablo dipnotları | GEÇTİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 2025 | Tablo 3.1.4 (4a) | il satırı iç tutarlılık (alt kırılım=E, E+K=T) | GEÇTİ |  |
| 2025 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_e] | GEÇTİ | Σil=566278 + ile atanmamış=0 ; toplam=566278 |
| 2025 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza_k] | GEÇTİ | Σil=199761 + ile atanmamış=0 ; toplam=199761 |
| 2025 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [kaza] | GEÇTİ | Σil=766039 + ile atanmamış=0 ; toplam=766039 |
| 2025 | Tablo 3.1.4 (4a) | Σ il + ile atanmamış = Toplam [mh] | GEÇTİ | Σil=815 + ile atanmamış=101 ; toplam=916 |
| 2025 | Tablo 3.1.4 (4a) | ile atanmamış hacim [mh] | GEÇTİ | 101 (11.03%) — Bilinmeyen Unknown; Sigortalılığı sona erdikten sonra meslek hastalığı |
| 2025 | Tablo 3.1.4 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2025 | Tablo 3.1.5 (4a) | il satırı iç tutarlılık (E+K=T) | GEÇTİ |  |
| 2025 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_e] | GEÇTİ | Σil=1864 + ile atanmamış=0 ; toplam=1864 |
| 2025 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_k] | GEÇTİ | Σil=67 + ile atanmamış=0 ; toplam=67 |
| 2025 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum] | GEÇTİ | Σil=1931 + ile atanmamış=0 ; toplam=1931 |
| 2025 | Tablo 3.1.5 (4a) | Σ il + ile atanmamış = Toplam [olum_mh] | GEÇTİ | Σil=0 + ile atanmamış=0 ; toplam=0 |
| 2025 | Tablo 3.1.5 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2025 | Tablo 3.1.6 (4a) | il satırı iç tutarlılık (ayakta+yatarak=toplam) | GEÇTİ |  |
| 2025 | Tablo 3.1.6 (4a) | Σ il + ile atanmamış = Toplam [gig_gun] | GEÇTİ | Σil=4639930 + ile atanmamış=0 ; toplam=4639930 |
| 2025 | Tablo 3.1.6 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2025 | Tablo 3.1.32 (4a) | il satırı iç tutarlılık (aynı yıl+geçmiş=toplam) | GEÇTİ |  |
| 2025 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_ik] | GEÇTİ | Σil=3372 + ile atanmamış=0 ; toplam=3372 |
| 2025 | Tablo 3.1.32 (4a) | Σ il + ile atanmamış = Toplam [sig_mh] | GEÇTİ | Σil=165 + ile atanmamış=0 ; toplam=165 |
| 2025 | Tablo 3.1.32 (4a) | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2025 | TABLO-1.11 | Σ il = Genel toplam [isyeri] | GEÇTİ | Σil=2303874 genel=2303874 |
| 2025 | TABLO-1.11 | Σ il = Genel toplam [sigortali] | GEÇTİ | Σil=16943851 genel=16943851 |
| 2025 | TABLO-1.11 | Σ il = Genel toplam [insaat_sigortali] | GEÇTİ | Σil=2126760 genel=2126760 |
| 2025 | TABLO-1.11 | Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında | GEÇTİ | 87 NACE satırı + kodsuz: [Ek-9 Ev Hizmetlerinde 10 Günden Fazla Çalışanlar] |
| 2025 | TABLO-1.11 | boş hücre sayısı (0 kabul edildi) | GEÇTİ | 0 |
| 2025 | TABLO-1.11 | tablo dipnotları | GEÇTİ | Not: 1- Faaliyet gruplarının ingilizceleri ekte yer almaktadır. || Note: 1. See Appendix for the english name of branch of activities |
| 0 | Eurostat | kapsam [nufus_1ocak] | GEÇTİ | 81 il tam yıllar: 2001–2025 |
| 0 | Eurostat | kapsam [gsyh_milyon_tl] | GEÇTİ | 81 il tam yıllar: 2000–2024 |
| 0 | Eurostat | kapsam [gsyh_kisi_pps] | GEÇTİ | 81 il tam yıllar: 2000–2024 |
| 2022 | TÜİK iç göç | dosya yılı = dipnot yılı | GEÇTİ | TÜİK, İç Göç İstatistikleri, 2022 |
| 2022 | TÜİK iç göç | Σ il = Toplam [nufus_yilsonu_tuik] | GEÇTİ | Σil=85279553 toplam=85279553 |
| 2022 | TÜİK iç göç | Σ il = Toplam [aldigi_goc] | GEÇTİ | Σil=2791156 toplam=2791156 |
| 2022 | TÜİK iç göç | Σ il = Toplam [net_goc] | GEÇTİ | Σil=0 toplam=0 |
| 2022 | TÜİK iç göç | aldığı − verdiği = net | GEÇTİ |  |
| 2023 | TÜİK iç göç | dosya yılı = dipnot yılı | GEÇTİ | TÜİK, İç Göç İstatistikleri, 2023 |
| 2023 | TÜİK iç göç | Σ il = Toplam [nufus_yilsonu_tuik] | GEÇTİ | Σil=85372377 toplam=85372377 |
| 2023 | TÜİK iç göç | Σ il = Toplam [aldigi_goc] | GEÇTİ | Σil=3450953 toplam=3450953 |
| 2023 | TÜİK iç göç | Σ il = Toplam [net_goc] | GEÇTİ | Σil=0 toplam=0 |
| 2023 | TÜİK iç göç | aldığı − verdiği = net | GEÇTİ |  |
| 2024 | TÜİK iç göç | dosya yılı = dipnot yılı | GEÇTİ | TÜİK, İç Göç İstatistikleri, 2024 |
| 2024 | TÜİK iç göç | Σ il = Toplam [nufus_yilsonu_tuik] | GEÇTİ | Σil=85664944 toplam=85664944 |
| 2024 | TÜİK iç göç | Σ il = Toplam [aldigi_goc] | GEÇTİ | Σil=2682673 toplam=2682673 |
| 2024 | TÜİK iç göç | Σ il = Toplam [net_goc] | GEÇTİ | Σil=0 toplam=0 |
| 2024 | TÜİK iç göç | aldığı − verdiği = net | GEÇTİ |  |
| 2025 | TÜİK iç göç | dosya yılı = dipnot yılı | GEÇTİ | TÜİK, İç Göç İstatistikleri, 2025 |
| 2025 | TÜİK iç göç | Σ il = Toplam [nufus_yilsonu_tuik] | GEÇTİ | Σil=86092168 toplam=86092168 |
| 2025 | TÜİK iç göç | Σ il = Toplam [aldigi_goc] | GEÇTİ | Σil=2475019 toplam=2475019 |
| 2025 | TÜİK iç göç | Σ il = Toplam [net_goc] | GEÇTİ | Σil=0 toplam=0 |
| 2025 | TÜİK iç göç | aldığı − verdiği = net | GEÇTİ |  |
| 0 | Nüfus | Eurostat(1 Ocak t+1) = TÜİK ADNKS(31 Aralık t), örtüşen il-yıllar | GEÇTİ | 243 il-yıl; maks fark=0 |
| 2010 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=909746 toplam=909746 |
| 2011 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=653419 toplam=653419 |
| 2012 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=773309 toplam=773309 |
| 2013 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=841996 toplam=841996 |
| 2014 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=1034911 toplam=1034911 |
| 2015 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=905722 toplam=905722 |
| 2016 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=1018082 toplam=1018082 |
| 2017 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=1419650 toplam=1419650 |
| 2018 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=687264 toplam=687264 |
| 2019 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=324915 toplam=324915 |
| 2020 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=563733 toplam=563733 |
| 2021 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=742364 toplam=742364 |
| 2022 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=721597 toplam=721597 |
| 2023 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=924822 toplam=924822 |
| 2024 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=853981 toplam=853981 |
| 2025 | TÜİK yapı izni | Σ il = Toplam [ruhsat_daire] | GEÇTİ | Σil=1191170 toplam=1191170 |
| 2010 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=430333 toplam=430333 |
| 2011 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=558988 toplam=558988 |
| 2012 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=557203 toplam=557203 |
| 2013 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=727956 toplam=727956 |
| 2014 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=780129 toplam=780129 |
| 2015 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=735673 toplam=735673 |
| 2016 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=759879 toplam=759879 |
| 2017 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=837681 toplam=837681 |
| 2018 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=907604 toplam=907604 |
| 2019 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=750090 toplam=750090 |
| 2020 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=608658 toplam=608658 |
| 2021 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=636142 toplam=636142 |
| 2022 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=652023 toplam=652023 |
| 2023 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=539136 toplam=539136 |
| 2024 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=636001 toplam=636001 |
| 2025 | TÜİK yapı izni | Σ il = Toplam [iskan_daire] | GEÇTİ | Σil=692333 toplam=692333 |
| 0 | SBB hasar | Σ 11 il = rapor bölge toplamı [konut_acil_agir_yikik_2023] | GEÇTİ | Σ=518009 rapor=518009 |
| 0 | SBB hasar | Σ 11 il = rapor bölge toplamı [konut_orta_2023] | GEÇTİ | Σ=131577 rapor=131577 |
| 0 | SBB hasar | Σ 11 il = rapor bölge toplamı [konut_az_2023] | GEÇTİ | Σ=1279727 rapor=1279727 |
| 0 | SBB hasar | Σ 11 il = rapor bölge toplamı [toplam_bina_2023] | GEÇTİ | Σ=2618697 rapor=2618697 |
| 0 | SBB hasar | Σ 11 il = rapor bölge toplamı [konut_orta_ustu_2026] | GEÇTİ | Σ=632667 rapor=632667 |
| 0 | SBB hasar | Σ 11 il = rapor bölge toplamı [kura_konut_2026] | GEÇTİ | Σ=432828 rapor=432828 |
| 0 | SBB hasar | il kümesi = OHAL 11 il | GEÇTİ |  |

</details>
