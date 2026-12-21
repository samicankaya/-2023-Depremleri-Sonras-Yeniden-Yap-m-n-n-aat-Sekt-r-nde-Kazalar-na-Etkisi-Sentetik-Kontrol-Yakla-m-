# Sektör verisi (θ_W) — üretim ve kalite raporu

Betik: `scripts/build_sektor.py` (modül `src/deprem_isg/sektor.py`). Kontroller: **36/36 geçti**.

## Tanımlar
- Sektör grupları (NACE bölüm kodu): madencilik 05–09, imalat 10–33, inşaat 41–43, ulaştırma 49–53, diğer (kalan).
- Pay: SGK Bölüm 3, Tablo 3.1.1 (4a) bölüm alt toplamları (kaza, 5+ = Erkek 5+ + Kadın 5+) ve Tablo 3.1.2 (4a)
  (iş kazası sonucu ölüm, Toplam). Payda: Bölüm 1, Tablo 1.11 il × bölüm zorunlu sigortalı (ulusal = Σ il).
- λ_st = ulusal sonuç_st / ulusal sigortalı_st; E_std_it = Σ_s S_its · λ_st (`beklenen_std.csv`).
- Sınıflama: kaza tabloları 2024'ten, Tablo 1.11 2025'ten NACE Rev.2.1 (bölüm sayısı 88 → 87). 2024'te pay
  Rev.2.1, payda Rev.2: 41.10'un 68.12'ye geçişi nedeniyle inşaat λ'sı 2024'te ≈ %1 aşağı yanlı olabilir.
- 2016 üretilmez (Tablo 1.11 stajyer/kursiyer içerir, H-01). 2018 5+ kırılımı bozuktur; `kaza_g5p` için kullanılmaz.

## Ulusal sektör grubu × yıl

| Yıl | Grup | Sigortalı | Ciddi kaza (5+) | Ölüm | 5+ / 100 bin | Ölüm / 100 bin |
|---|---|---|---|---|---|---|
| 2017 | diger | 7.669.731 | 24.645 | 385 | 321.3 | 5.0 |
| 2017 | imalat | 3.668.237 | 62.632 | 311 | 1707.4 | 8.5 |
| 2017 | insaat | 2.083.438 | 18.565 | 587 | 891.1 | 28.2 |
| 2017 | madencilik | 140.660 | 6.357 | 86 | 4519.4 | 61.1 |
| 2017 | ulastirma | 874.911 | 6.211 | 264 | 709.9 | 30.2 |
| 2018 | diger | 7.935.362 | 11.582 | 370 | 146.0 | 4.7 |
| 2018 | imalat | 3.631.873 | 30.650 | 299 | 843.9 | 8.2 |
| 2018 | insaat | 1.601.184 | 9.130 | 591 | 570.2 | 36.9 |
| 2018 | madencilik | 137.332 | 2.802 | 57 | 2040.3 | 41.5 |
| 2018 | ulastirma | 875.525 | 2.811 | 224 | 321.1 | 25.6 |
| 2019 | diger | 8.140.641 | 27.012 | 310 | 331.8 | 3.8 |
| 2019 | imalat | 3.774.496 | 61.139 | 205 | 1619.8 | 5.4 |
| 2019 | insaat | 1.294.788 | 11.978 | 368 | 925.1 | 28.4 |
| 2019 | madencilik | 134.327 | 6.191 | 48 | 4608.9 | 35.7 |
| 2019 | ulastirma | 919.811 | 6.482 | 216 | 704.7 | 23.5 |
| 2020 | diger | 8.358.170 | 25.945 | 337 | 310.4 | 4.0 |
| 2020 | imalat | 4.099.082 | 62.403 | 240 | 1522.4 | 5.9 |
| 2020 | insaat | 1.587.666 | 12.850 | 347 | 809.4 | 21.9 |
| 2020 | madencilik | 141.692 | 5.990 | 66 | 4227.5 | 46.6 |
| 2020 | ulastirma | 951.802 | 6.180 | 241 | 649.3 | 25.3 |
| 2021 | diger | 8.856.692 | 33.923 | 367 | 383.0 | 4.1 |
| 2021 | imalat | 4.433.585 | 84.304 | 297 | 1901.5 | 6.7 |
| 2021 | insaat | 1.630.678 | 17.060 | 386 | 1046.2 | 23.7 |
| 2021 | madencilik | 152.184 | 7.746 | 75 | 5089.9 | 49.3 |
| 2021 | ulastirma | 1.044.965 | 8.147 | 257 | 779.6 | 24.6 |
| 2022 | diger | 9.543.450 | 38.304 | 400 | 401.4 | 4.2 |
| 2022 | imalat | 4.668.933 | 89.422 | 330 | 1915.3 | 7.1 |
| 2022 | insaat | 1.808.486 | 17.929 | 422 | 991.4 | 23.3 |
| 2022 | madencilik | 158.968 | 8.290 | 105 | 5214.9 | 66.1 |
| 2022 | ulastirma | 1.114.652 | 8.897 | 260 | 798.2 | 23.3 |
| 2023 | diger | 8.995.184 | 38.998 | 489 | 433.5 | 5.4 |
| 2023 | imalat | 4.244.244 | 91.648 | 492 | 2159.3 | 11.6 |
| 2023 | insaat | 1.928.297 | 19.210 | 552 | 996.2 | 28.6 |
| 2023 | madencilik | 146.115 | 7.927 | 86 | 5425.2 | 58.9 |
| 2023 | ulastirma | 1.061.522 | 9.087 | 347 | 856.0 | 32.7 |
| 2024 | diger | 9.193.347 | 40.423 | 443 | 439.7 | 4.8 |
| 2024 | imalat | 4.153.573 | 91.372 | 478 | 2199.8 | 11.5 |
| 2024 | insaat | 1.991.728 | 19.791 | 552 | 993.7 | 27.7 |
| 2024 | madencilik | 142.445 | 7.640 | 70 | 5363.5 | 49.1 |
| 2024 | ulastirma | 1.094.810 | 9.428 | 354 | 861.2 | 32.3 |
| 2025 | diger | 9.520.285 | 44.489 | 518 | 467.3 | 5.4 |
| 2025 | imalat | 4.034.772 | 88.683 | 420 | 2198.0 | 10.4 |
| 2025 | insaat | 2.126.760 | 18.807 | 586 | 884.3 | 27.6 |
| 2025 | madencilik | 139.666 | 7.093 | 67 | 5078.5 | 48.0 |
| 2025 | ulastirma | 1.097.176 | 9.535 | 340 | 869.0 | 31.0 |

## Çıktı SHA-256 (LF)
- `data/processed/sektor_ulusal_grup.csv`: `fa5bc1bcbeb7dd5a99c5878a60986a6e937967aba1f0fabcebc476e75ef275fb`
- `data/processed/il_sektor_sigortali.csv`: `8311fd4f3188e6b768a6ae52556e3e60524f0cd518be1d8c2b11df9f74d8664a`
- `data/processed/beklenen_std.csv`: `d96773798a3ce8425d660b676f77867efc692c5bc0f88e88e1237db5eaaf952a`
