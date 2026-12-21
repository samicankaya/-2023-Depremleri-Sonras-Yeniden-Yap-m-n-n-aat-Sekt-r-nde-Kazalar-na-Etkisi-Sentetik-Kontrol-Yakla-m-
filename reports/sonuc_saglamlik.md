# Heterojenlik ve sağlamlık (dondurulmuş plan v1, §9–§10)

> Plan SHA-256 `9f13c082c3892cee4fa24dea5d32cebfbdcf242e24c8fe410e0c223c2593c219` (etiket `plan-v1`). Betik `scripts/saglamlik.py`. Her analizde RI o analizin donör
> havuzu ve tedavi il sayısıyla yeniden kuruldu (≤ 500.000 atamada tam sayım). "Durum" plan §4.2 tablosunun bu
> analize uygulanmış hâlidir (betimsel; birincil karar değişmez). Tanım netleştirmeleri: `docs/sapmalar.md`.

## 1. Heterojenlik: hasar katmanları (§9; keşifsel)

| Katman | Atama | A: θ [aralık] p | B: θ [aralık] p | MDE⁺ A / B | Durum |
|---|---|---|---|---|---|
| Hafif-3 (Diyarbakır, Şanlıurfa, Adana) | tam (34.220) | +0,076 [−0,051; +0,181] p 0,2174 | −0,024 [−0,212; +0,139] p 0,7741 | 0,168 / 0,255 | 4 |
| Ağır-4 (Hatay, Kahramanmaraş, Adıyaman, Malatya) | tam (487.635) | +0,004 [−0,104; +0,091] p 0,9745 | −0,068 [−0,200; +0,076] p 0,3634 | 0,145 / 0,195 | 4 |
| Orta-4 (Osmaniye, Elazığ, Kilis, Gaziantep) | tam (487.635) | +0,115 [+0,007; +0,201] p 0,0374 | −0,065 [−0,197; +0,080] p 0,3896 | 0,145 / 0,195 | 4 |

## 2. Sağlamlık (§10)

| Analiz | Atama | A: θ [aralık] p | B: θ [aralık] p | Durum |
|---|---|---|---|---|
| 1. Tedavi = OHAL-10 (Elazığ hariç, donöre de alınmaz) | 10.000 | +0,066 [−0,003; +0,123] p 0,0620 | −0,066 [−0,131; +0,030] p 0,2028 | 4 |
| 3. Payda aktif 4/1-a (zorunlu + stajyer + çırak), ön dönem 2019–2022 | 10.000 | +0,098 [+0,032; +0,153] p 0,0014 | −0,003 [−0,108; +0,111] p 0,9463 | 4 |
| 4. 2025 hariç (θ = θ_2024) | 10.000 | +0,043 [−0,021; +0,099] p 0,2308 | −0,053 [−0,116; +0,023] p 0,1884 | 4 |
| 4b. θ_W, 2025 hariç (θ_W = θ_W,2024; Tablo 1.11 2025'te NACE Rev.2.1) | 10.000 | +0,016 [−0,039; +0,068] p 0,6207 | −0,062 [−0,119; +0,013] p 0,1174 | 4 |
| 5a. Donör: birinci halka komşular dahil (70 il) | 10.000 | +0,064 [−0,017; +0,122] p 0,1108 | −0,063 [−0,143; +0,032] p 0,1916 | 4 |
| 5b. Donör: 2023 göç şoku en büyük 10 il hariç (Gümüşhane, Çankırı, Kırıkkale, Bayburt, Ardahan, Siirt, Tokat, Sinop, Giresun, Ağrı) | 10.000 | +0,069 [+0,009; +0,123] p 0,0212 | −0,053 [−0,111; +0,034] p 0,2872 | 4 |
| 5c. Donör: İstanbul hariç | 10.000 | +0,069 [−0,003; +0,130] p 0,0596 | −0,046 [−0,121; +0,044] p 0,3566 | 4 |
| 6. 2016 dahil (revize payda) ön dönem | 10.000 | +0,068 [+0,002; +0,123] p 0,0426 | −0,038 [−0,127; +0,057] p 0,4880 | 4 |
| 9. θ_W, inşaat / diğer ikilisi (B Holm kestiricisi; A da) | 10.000 | +0,078 [+0,009; +0,134] p 0,0230 | −0,044 [−0,107; +0,046] p 0,3662 | 4 |
| 2. LOO: Adana çıkarıldı | 10.000 | +0,069 [+0,001; +0,127] p 0,0460 | −0,041 [−0,105; +0,056] p 0,4438 | 4 |
| 2. LOO: Adıyaman çıkarıldı | 10.000 | +0,061 [−0,007; +0,119] p 0,0866 | −0,067 [−0,131; +0,030] p 0,1984 | 4 |
| 2. LOO: Diyarbakır çıkarıldı | 10.000 | +0,065 [−0,003; +0,123] p 0,0632 | −0,069 [−0,134; +0,027] p 0,1792 | 4 |
| 2. LOO: Elazığ çıkarıldı | 10.000 | +0,066 [−0,003; +0,123] p 0,0620 | −0,066 [−0,131; +0,030] p 0,2028 | 4 |
| 2. LOO: Gaziantep çıkarıldı | 10.000 | +0,033 [−0,035; +0,091] p 0,3704 | −0,043 [−0,108; +0,053] p 0,4128 | 4 |
| 2. LOO: Hatay çıkarıldı | 10.000 | +0,072 [+0,003; +0,129] p 0,0376 | −0,063 [−0,128; +0,033] p 0,2252 | 4 |
| 2. LOO: Malatya çıkarıldı | 10.000 | +0,083 [+0,015; +0,141] p 0,0126 | −0,045 [−0,109; +0,052] p 0,3978 | 4 |
| 2. LOO: Kahramanmaraş çıkarıldı | 10.000 | +0,081 [+0,012; +0,138] p 0,0174 | −0,038 [−0,103; +0,058] p 0,4712 | 4 |
| 2. LOO: Şanlıurfa çıkarıldı | 10.000 | +0,068 [−0,000; +0,126] p 0,0506 | −0,062 [−0,126; +0,035] p 0,2394 | 4 |
| 2. LOO: Kilis çıkarıldı | 10.000 | +0,067 [−0,002; +0,125] p 0,0562 | −0,055 [−0,119; +0,042] p 0,3026 | 4 |
| 2. LOO: Osmaniye çıkarıldı | 10.000 | +0,081 [+0,012; +0,138] p 0,0172 | −0,048 [−0,112; +0,049] p 0,3684 | 4 |

Tek kestiricili sağlamlıklar (eşit il ağırlıklı Aort dağılımı küçük illerde il θ_i ortalaması negatif olduğundan
0 değil ≈ −0,05 merkezli ve sola çarpıktır; aralık bu yüzden asimetriktir):

| Analiz | Kestirici | θ [aralık] p |
|---|---|---|
| 7. Eşit il ağırlıklı: il başına θ_i ortalaması (A, B) ve il ortalamalı SDID | Aort | +0,078 [−0,002; +0,296] p 0,0540 |
| 7. Eşit il ağırlıklı: il başına θ_i ortalaması (A, B) ve il ortalamalı SDID | Bort | −0,045 [−0,145; +0,215] p 0,9093 |
| 7. Eşit il ağırlıklı: il başına θ_i ortalaması (A, B) ve il ortalamalı SDID | Cil | +0,076 [−0,026; +0,204] p 0,1538 |
| 8. Taban ön dönem ortalaması (A0) | A0 | +0,181 [+0,054; +0,279] p 0,0016 |

**5d. Donör leave-one-out:** 60 donör tek tek çıkarıldı. A: θ +0,062 … +0,073, p 0,0112 … 0,0596. B: θ −0,061 … −0,046, p 0,1688 … 0,3566. Karar durumları: durum 4: 60.

## 3. Farklı kestirim hedefi (sağlamlık sayılmaz; sayım/yük değişimi)

| Analiz | Atama | A: θ [aralık] p | B: θ [aralık] p | Durum |
|---|---|---|---|---|
| Farklı hedef: sabit 2022 paydası (sayım değişimi) | 10.000 | +0,170 [+0,072; +0,233] p 0,0002 | +0,014 [−0,075; +0,133] p 0,8101 | 2 |
| Farklı hedef: nüfus paydası | 10.000 | +0,187 [+0,094; +0,252] p 0,0002 | +0,025 [−0,062; +0,154] p 0,6425 | 2 |

## 4. İl bazında betimsel tablo (§5; küçültme yok, test yok)

| İl | θ_i A | θ_i B | Kurası çekilen afet konutu / 1000 kişi |
|---|---|---|---|
| Malatya | −0,031 | −0,154 | 93,0 |
| Hatay | +0,035 | −0,088 | 86,9 |
| Adıyaman | +0,323 | +0,199 | 63,8 |
| Kahramanmaraş | −0,094 | −0,217 | 57,9 |
| Elazığ | −0,207 | −0,331 | 25,1 |
| Osmaniye | −0,157 | −0,280 | 21,8 |
| Kilis | +0,527 | +0,404 | 17,3 |
| Gaziantep | +0,174 | +0,051 | 13,8 |
| Diyarbakır | +0,103 | −0,021 | 9,5 |
| Şanlıurfa | +0,114 | −0,009 | 6,2 |
| Adana | +0,071 | −0,053 | 5,3 |

θ_i^A − θ_i^B her ilde aynıdır (B, A'dan yalnız grup düzeyi eğilimle ayrılır), bu yüzden iller arası sıralama
aynıdır. Spearman ρ (θ_i ile doz) = −0,32 (n = 11; test yapılmaz). Doz, inşaat payı ve sigortalı
değişimiyle güçlü ilişkili olduğundan nedensel doz–yanıt yorumu yapılmaz (§9).

## 5. Plasebo önbelleği manifesti

Her dağılım `data/interim/saglamlik/` altında; anahtar = spesifikasyon karması (`plasebo_anahtari`). Bu rapordaki
bütün dağılımlar commit edilmiş koddan temiz önbellekle üretilmiştir.

| Analiz | Kestirici | Dosya | SHA-256 |
|---|---|---|---|
| ohal10 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| ohal10 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| payda_aktif | A | `956f42fa3f23c964dfd5.npy` | `ff49e74c8ed82486…` |
| payda_aktif | B | `f4d26c0f167fc294fc36.npy` | `4cec90352153cae5…` |
| yil2025haric | A | `47f223fbffc534a22f23.npy` | `cfea24d67e8cc84e…` |
| yil2025haric | B | `0bb77031b63dcf407505.npy` | `146e41941790f36c…` |
| thetaW_2025haric | A | `9b4d96dc16b45a3dbe36.npy` | `b6fcfff6b5b59073…` |
| thetaW_2025haric | B | `c236610f2889a5b54150.npy` | `722fdd8f32b0ae6b…` |
| komsu_dahil | A | `186b2d850a839432df88.npy` | `bc0a0314a44470ed…` |
| komsu_dahil | B | `39ecab76186073afd273.npy` | `9fdcd279ff8c4881…` |
| goc10_haric | A | `566b7661179bea148071.npy` | `32bb42aaa90c39e0…` |
| goc10_haric | B | `8dfc4a0e2fb1adc1b29a.npy` | `3fe733190e9c826b…` |
| istanbul_haric | A | `cd645669febb98c4897a.npy` | `fda783a02d65a83f…` |
| istanbul_haric | B | `368b557f25fdea022427.npy` | `33db409b65042261…` |
| yil2016 | A | `3cd86a8a8f712ad66d5f.npy` | `ba74d8dc26af8bda…` |
| yil2016 | B | `db3b998473d97fca1e29.npy` | `c00f1097b2e0aff7…` |
| esit_agirlik | Aort | `18a7cd99f640ee07ca6a.npy` | `9332f8959c2c6474…` |
| esit_agirlik | Bort | `c3164485b956e91b900f.npy` | `630e01bada68346a…` |
| esit_agirlik | Cil | `573f23f118aaac135781.npy` | `ebbd29b4204f633b…` |
| A0 | A0 | `bb144927a9c993c7ce29.npy` | `ed8565f3713d4501…` |
| thetaW_2grup | A | `c8f24dfb5989deef397b.npy` | `7f00d8721d1cd6e5…` |
| thetaW_2grup | B | `750efcd772ae26cee990.npy` | `495876fa848aa623…` |
| sabit2022 | A | `92d6b5166bc5c2d3e322.npy` | `5749db17125dd07c…` |
| sabit2022 | B | `58b250adaadd6b5bf6a2.npy` | `a44f56a4910d0899…` |
| nufus | A | `50c8b913a3ed5ba14b00.npy` | `084d04e64a7c298b…` |
| nufus | B | `c0a3a59ad6dde0bb53c9.npy` | `503485cd6bc12fab…` |
| loo_1 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_1 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| loo_2 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_2 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| loo_21 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_21 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| loo_23 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_23 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| loo_27 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_27 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| loo_31 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_31 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| loo_44 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_44 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| loo_46 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_46 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| loo_63 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_63 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| loo_79 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_79 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| loo_80 | A | `5ea27b894a6252848876.npy` | `08a42d4efb3089e4…` |
| loo_80 | B | `ec6ae2941149d7835abc.npy` | `31d8c204d3cf5644…` |
| hafif3 | A | `14c472a8e75a3aac8d38.npy` | `a5e323a8400e130e…` |
| hafif3 | B | `b9e00ba24c6882b69d1e.npy` | `5ba2303f6a6ea259…` |
| agir4 | A | `8f4200db190f7278f9aa.npy` | `a8e63e5b36dffbdc…` |
| agir4 | B | `1d56e68439c1e7cbfebf.npy` | `01ce63b230ab1422…` |
| orta4 | A | `8f4200db190f7278f9aa.npy` | `a8e63e5b36dffbdc…` |
| orta4 | B | `1d56e68439c1e7cbfebf.npy` | `01ce63b230ab1422…` |
| dloo_3 | A | `217b4057bb91b8109093.npy` | `9a70dad1958728f8…` |
| dloo_3 | B | `f4794693453ba26d3554.npy` | `3048ec0650de44a3…` |
| dloo_4 | A | `e6312995c938532bcf41.npy` | `1aa07f76915f185d…` |
| dloo_4 | B | `6984f1f216ad39b09ff7.npy` | `5d9a1651d095f3c1…` |
| dloo_5 | A | `0ab76f0ed00fa9614114.npy` | `29e91c0da936709e…` |
| dloo_5 | B | `276893eb8bfa36085a71.npy` | `155269dba8453bae…` |
| dloo_6 | A | `9fd009fa352745a977e6.npy` | `89ceafd9a107eafb…` |
| dloo_6 | B | `91e8e0d207d54a0018f4.npy` | `2aa3a1041bfd88c5…` |
| dloo_7 | A | `2c4163c4bbe81163b94d.npy` | `c424c525624040a4…` |
| dloo_7 | B | `fbd36bad31b17781844c.npy` | `caa9d775368912b5…` |
| dloo_8 | A | `fe6c06517673a543effc.npy` | `13419a49cf7bedbc…` |
| dloo_8 | B | `e3892515d72254196a5e.npy` | `e8b6fe9bae366bf1…` |
| dloo_9 | A | `6d798f7b79a316bc5094.npy` | `4defb5286ed0e3f9…` |
| dloo_9 | B | `8fe0d81badde4be8139b.npy` | `ac4c54e0b4287f6f…` |
| dloo_10 | A | `9838c52331fce5230eea.npy` | `1ef6575af3488ff6…` |
| dloo_10 | B | `84fe025b85c08972a7f3.npy` | `5c473fce03e9c0ba…` |
| dloo_11 | A | `4cb2a951e9b71b76964e.npy` | `e416044eac427d27…` |
| dloo_11 | B | `437092cb3ae59fe4a4b7.npy` | `bb1f3b3e209f8401…` |
| dloo_13 | A | `c54f85831d71e04d08dc.npy` | `2d139c14400b058f…` |
| dloo_13 | B | `3c5eb1b3ee66af37a9f9.npy` | `c7a5d05df2e81f30…` |
| dloo_14 | A | `84f8a8cbc2d8636da6e5.npy` | `a411ac49685213f4…` |
| dloo_14 | B | `7277541435592755266c.npy` | `c847a7f1758ad69e…` |
| dloo_15 | A | `beb15b68b5f0855e5240.npy` | `93b517c230ad7372…` |
| dloo_15 | B | `703dd40ba2472b29b18e.npy` | `f4f8a975423ae231…` |
| dloo_16 | A | `32de440ed39df15ca47c.npy` | `d53a10a3668d95c6…` |
| dloo_16 | B | `d866f68f36a3f4cf563a.npy` | `c7d088a39f4d11bf…` |
| dloo_17 | A | `9db947fa168eb4958d57.npy` | `c33c969ab5f9805b…` |
| dloo_17 | B | `9c48a4f6cb2203940f5d.npy` | `0954eaec57715fec…` |
| dloo_18 | A | `6b52ef5a59e8158d85b2.npy` | `7dc6841d1b8577a1…` |
| dloo_18 | B | `a2d0c7b3513931583171.npy` | `c591e9346618b377…` |
| dloo_19 | A | `64dc8704eef07053ce99.npy` | `ba7daaa28093a3a8…` |
| dloo_19 | B | `1a3c4871780c4f019007.npy` | `b5b35c86f9db925c…` |
| dloo_20 | A | `ffa3de75fda45d4d970c.npy` | `95e0e60b31aa1673…` |
| dloo_20 | B | `7b99dde9d87e6bf64dc7.npy` | `621bbba629d413a0…` |
| dloo_22 | A | `5fd456b4f79c4ae138dd.npy` | `3849094a6cbd75a1…` |
| dloo_22 | B | `dbcce615502f24aa60cc.npy` | `0b825784dce6f1ca…` |
| dloo_25 | A | `d9d360b41bd2d85e59af.npy` | `5dce8bb82e6e243f…` |
| dloo_25 | B | `9f096fdb5592b3243e8d.npy` | `d7c3cbabecc92ebe…` |
| dloo_26 | A | `60d654a33ae148ae822e.npy` | `e999f3eb534167ac…` |
| dloo_26 | B | `85fcc1f169cfa4c0a22b.npy` | `760ed7a27914664f…` |
| dloo_28 | A | `8008cf606bb4a25b674f.npy` | `fe8493f77da6a2b9…` |
| dloo_28 | B | `45e04ac6120d4d16bf23.npy` | `8dc47f27f53cf753…` |
| dloo_29 | A | `acc08f8345517e68c1cd.npy` | `edc2eb754f88c6dc…` |
| dloo_29 | B | `52f8334d0e33dd29419d.npy` | `824d657b57fe0b2a…` |
| dloo_30 | A | `bfb73e375e3f835d664f.npy` | `76ad16dd3c54a2d8…` |
| dloo_30 | B | `52045478c0f1e79a0613.npy` | `7bc133a3676dc19c…` |
| dloo_32 | A | `746d9131ba1dc28f8f32.npy` | `5117650fcb5b77db…` |
| dloo_32 | B | `e0898c4feaec7b14eef9.npy` | `7954d9ba4d1ef117…` |
| dloo_34 | A | `cd645669febb98c4897a.npy` | `fda783a02d65a83f…` |
| dloo_34 | B | `368b557f25fdea022427.npy` | `33db409b65042261…` |
| dloo_35 | A | `560429ef1694152b15d5.npy` | `72e0d86121642052…` |
| dloo_35 | B | `e0742b264aa1f397c760.npy` | `4a567eb73c4b8c5b…` |
| dloo_36 | A | `c6e95c6ac4c817719574.npy` | `ee18199d79a5df71…` |
| dloo_36 | B | `d886840488d000df91b0.npy` | `9bae1a05352b10b6…` |
| dloo_37 | A | `2c400a5e04da2ca51a3b.npy` | `03ca7d18fd19529b…` |
| dloo_37 | B | `2d79d43414d1ff6291f2.npy` | `2ca56faa021c810f…` |
| dloo_39 | A | `b83ff0bb29321bc6b5dd.npy` | `dec326f4cf7b7240…` |
| dloo_39 | B | `6fe623f55e5d94e4f499.npy` | `56c5d3203a5c9ef1…` |
| dloo_40 | A | `26d78dec10172f52c0a1.npy` | `bc1e069b79a1aa62…` |
| dloo_40 | B | `6e234ea6c4ddb1e40009.npy` | `2aaafd761f4b3c54…` |
| dloo_41 | A | `fb663ad38d70fae079cb.npy` | `b2449d0f3365fa04…` |
| dloo_41 | B | `ee6db7f23110c57df65e.npy` | `dfe89bfb088ddc8b…` |
| dloo_42 | A | `4ed057e8f2b2b549c64f.npy` | `16ab0a0061183892…` |
| dloo_42 | B | `13468e115d11f7365c34.npy` | `4e7d8cf8ef6afcea…` |
| dloo_43 | A | `dbdd42016ed9aa1ea261.npy` | `7d1439823088b291…` |
| dloo_43 | B | `faa1785be9c56095be15.npy` | `6332276a2befc68a…` |
| dloo_45 | A | `bbc23bf8e0da766ffcb6.npy` | `02883f894889ee91…` |
| dloo_45 | B | `d37dfa8fb3ee24887cf6.npy` | `3878fa60208edfbe…` |
| dloo_48 | A | `10927ffc620ef63fd3ed.npy` | `61253ba08395a59b…` |
| dloo_48 | B | `a24be53da755e76e2e96.npy` | `4c4680677eb42083…` |
| dloo_50 | A | `b4fbc91bf5068ccd0009.npy` | `b9f4f49e699f890e…` |
| dloo_50 | B | `88f48b0c303891c30cad.npy` | `3b2a55dbf25baa05…` |
| dloo_52 | A | `412540b31a8eb8a65f0f.npy` | `aa9b3ffd4affd7a7…` |
| dloo_52 | B | `ba49f1dae903399d1496.npy` | `290b78ceaada0a99…` |
| dloo_53 | A | `cb8cc04104806fb65693.npy` | `f6f31756f379cb8c…` |
| dloo_53 | B | `d1ef76e6db85d31bfb7b.npy` | `fca1addcd6c74750…` |
| dloo_54 | A | `580ea490cf80c9a5b5f4.npy` | `f7bd72301fd3d9ee…` |
| dloo_54 | B | `1bbfc71eb91e6b441c86.npy` | `3f041170b48ccc4e…` |
| dloo_55 | A | `f370665572a5e3a31a05.npy` | `3d95ac8d7adefa57…` |
| dloo_55 | B | `2c753695d1decec282e5.npy` | `4daf4be0b5684805…` |
| dloo_56 | A | `81e4633525888ebf351b.npy` | `ab6c0f3552debbea…` |
| dloo_56 | B | `075f5ddbfe34753fbe1f.npy` | `dc8af1d613d0fe8e…` |
| dloo_57 | A | `2fa6ff2a8090c3cc212b.npy` | `fad88014047c3067…` |
| dloo_57 | B | `7d54ac571a36cc7ce56f.npy` | `b4e76cffa68d6299…` |
| dloo_59 | A | `f3300e4ecb37683dae21.npy` | `97e3e4ef3df19d32…` |
| dloo_59 | B | `4a80556e4457d78019f0.npy` | `24990a25707b25c1…` |
| dloo_60 | A | `4a0d6791df3cd2cd329a.npy` | `afd478847b0eafab…` |
| dloo_60 | B | `525631711cb6bdfcf015.npy` | `459ec74af26d3ac5…` |
| dloo_61 | A | `3a5eef60412090c2d464.npy` | `8c820f1de2d4ecf6…` |
| dloo_61 | B | `9f7e1107b91408a795ee.npy` | `161cd30c74849edb…` |
| dloo_64 | A | `d3bf0edb27a954831992.npy` | `861a2d49a39f340b…` |
| dloo_64 | B | `a9cbf4546b3e469e48d0.npy` | `d5c51b6504196fc8…` |
| dloo_65 | A | `c8f6bce563e062a9c366.npy` | `62643963d7453aa7…` |
| dloo_65 | B | `54957bb55b886faa7b54.npy` | `c860c6b556456b26…` |
| dloo_66 | A | `babb44ef3a330d6ac0d9.npy` | `e7dd93372fb9e683…` |
| dloo_66 | B | `a3db9f6a5fe2f794886f.npy` | `3e524259eadc12c8…` |
| dloo_67 | A | `ba2a3c81eec4d6eef8ec.npy` | `66c58752701497f2…` |
| dloo_67 | B | `e7cf1d157b206a46619d.npy` | `c08424a4597b7eba…` |
| dloo_68 | A | `28442396b8d7e8061a5e.npy` | `7942e709ffa72201…` |
| dloo_68 | B | `6da573b09fc29979a631.npy` | `d72a9ae13a5d48a7…` |
| dloo_69 | A | `e52053b1b9f5c6949924.npy` | `cda090fb0cab4916…` |
| dloo_69 | B | `5aa65a28688296a15165.npy` | `45191cf41eef4af4…` |
| dloo_70 | A | `9a27042c60a3c28a1f0f.npy` | `b5bc12ea4451bb4c…` |
| dloo_70 | B | `ec0201e11e9ff230a58c.npy` | `90503587df425012…` |
| dloo_71 | A | `74030c9bb102d8948035.npy` | `07af13156ab2e055…` |
| dloo_71 | B | `7b169b98e503300046c1.npy` | `838526a555f0b3d2…` |
| dloo_73 | A | `4df615eb283044e026a1.npy` | `b360a0147756d963…` |
| dloo_73 | B | `ed4fc3bf3d09a11d0647.npy` | `94c82e9fed0f522f…` |
| dloo_74 | A | `d5b751f15d9ceb7ca0a0.npy` | `e3243ffcb19bdb20…` |
| dloo_74 | B | `a9c1396bb215493acdda.npy` | `721e25421ecc6a7c…` |
| dloo_75 | A | `4cf53e7ebbfc20a0a285.npy` | `30df74a7fb793d14…` |
| dloo_75 | B | `6f087b4f5aaa25b3a622.npy` | `30644f9100cb153d…` |
| dloo_76 | A | `d473224d1ebb01c45f7c.npy` | `6abf2f44fa3af4e3…` |
| dloo_76 | B | `c91fea0ffc9f5cc831ab.npy` | `9526bbc8356c181c…` |
| dloo_77 | A | `e2fa4a6fcfc57c2755ea.npy` | `80ceb5a6dcda7fbd…` |
| dloo_77 | B | `2c690c7266ec5efbfc32.npy` | `337fa8adbd4fc9fc…` |
| dloo_78 | A | `c27ed002fc8cdee8185a.npy` | `ed4f3b3651fff6e2…` |
| dloo_78 | B | `defbbdb21a38b1d1f832.npy` | `877d2ee231ffe2ee…` |
| dloo_81 | A | `d4e95bffdcadb9af2a56.npy` | `54b440bbd81e9f69…` |
| dloo_81 | B | `8853aba8dfa757308ed4.npy` | `5a3a563036d8c113…` |
