# Heterojenlik ve sağlamlık (dondurulmuş plan v1, §9–§10)

> Plan SHA-256 `9f13c082c3892cee4fa24dea5d32cebfbdcf242e24c8fe410e0c223c2593c219` (etiket `plan-v1`). Betik `scripts/saglamlik.py`. Her analizde RI o analizin donör
> havuzu ve tedavi il sayısıyla yeniden kuruldu (≤ 500.000 atamada tam sayım). "Durum" plan §4.2 tablosunun bu
> analize uygulanmış hâlidir (betimsel; birincil karar değişmez). Tanım netleştirmeleri: `docs/sapmalar.md`.

## 1. Heterojenlik: hasar katmanları (§9; keşifsel)

| Analiz | Atama | A: θ [aralık] p | B: θ [aralık] p | Durum |
|---|---|---|---|---|
| Hafif-3 (Diyarbakır, Şanlıurfa, Adana) | tam (34.220) | +0,076 [−0,051; +0,181] p 0,2174 | −0,024 [−0,212; +0,139] p 0,7741 | 4 |
| Ağır-4 (Hatay, Kahramanmaraş, Adıyaman, Malatya) | tam (487.635) | +0,004 [−0,104; +0,091] p 0,9745 | −0,068 [−0,200; +0,076] p 0,3634 | 4 |
| Orta-4 (Osmaniye, Elazığ, Kilis, Gaziantep) | tam (487.635) | +0,115 [+0,007; +0,201] p 0,0374 | −0,065 [−0,197; +0,080] p 0,3896 | 4 |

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

Tek kestiricili sağlamlıklar:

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

Spearman ρ (θ_i ile doz): A −0,32, B −0,32. Doz, inşaat payı ve sigortalı değişimiyle güçlü
ilişkili olduğundan nedensel doz–yanıt yorumu yapılmaz (§9).
