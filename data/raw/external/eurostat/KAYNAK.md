# Eurostat dosyaları (API, 2026-12-18)

Türkiye NUTS3 bölgeleri = 81 il. Uç nokta: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<kod>?geoLevel=nuts3

| Dosya | Veri seti | Birim | Not |
|---|---|---|---|
| demo_r_pjanaggr3.json | demo_r_pjanaggr3 — Population on 1 January by broad age group, sex and NUTS 3 | kişi (age=TOTAL, sex=T) | **1 Ocak** değeri. TÜİK ADNKS yıl sonu (31 Aralık t) = Eurostat (t+1). Doğrulama: Eurostat 2023 toplam = TÜİK 2022 = 85.279.553. |
| nama_10r_3gdp_MIO_EUR.json | nama_10r_3gdp — GDP at current market prices by NUTS 3 | milyon EUR | Kur etkisi içerir; analizde kullanılmaz. |
| nama_10r_3gdp_MIO_NAC.json | aynı | milyon TL (cari) | |
| nama_10r_3gdp_PPS_HAB.json | aynı | kişi başı PPS (EU27_2020=temel) | İller arası karşılaştırma için tercih edilen ölçü. |

Türkiye için NUTS3 düzeyinde sektörel GVA (nama_10r_3gva) ve istihdam (nama_10r_3empers) mevcut değil (indirildi, boş geldi).
