# Birincil ve ikincil sonuçlar (dondurulmuş plan v1)

> Plan: `docs/on_analiz_plani_v1.md`, SHA-256 `9f13c082c3892cee4fa24dea5d32cebfbdcf242e24c8fe410e0c223c2593c219` (etiket `plan-v1`). Panel SHA `d6325c2cbf0652f7…`.
> Plasebo dağılımları dondurma öncesi üretilmiş olanlardır (SHA'ları plan §14 ile doğrulandı). Betik
> `scripts/tahmin.py`. Örneklem: Deprem bölgesi + Donör-60 (71 il). Ölçek: log oran; parantezde e^θ − 1.

## 1. Birincil sonuç: ciddi iş kazası (`kaza_g5p`), θ_T = 2024–25 ortalaması

| Kestirici | θ_T | %95 RI aralığı | RI p | Plasebo yüzdeliği | Not |
|---|---|---|---|---|---|
| **A** (imputasyon, taban 2022) | **+0,068** (+%7,1) | [+0,003; +0,124] | 0,0402 | 98,0 | paralel eğilim varsayımı altında (§5) |
| **B** (imputasyon, doğrusal eğilim) | **−0,055** (−%5,3) | [−0,118; +0,037] | 0,2804 | 14,0 | eğilim yalnız ön dönemden |
| C (SDID agrega; eşlik eden) | **+0,045** (+%4,6) | [−0,008; +0,106] | 0,0932 | 95,3 | karar kuralı dışında; corr(A, C) = 0,89 |

**Karar kuralı (§4.2): durum (4) — "Ön dönem eğilim varsayımına bağlı, belirsiz".**

- Yıllara göre: A 2023 −0,051, 2024 +0,043, 2025 +0,094; B 2023 −0,094,
  2024 −0,053, 2025 −0,056. 2023 (akut faz) "deprem + bildirim kesintisi" olarak etiketlidir,
  hipoteze girmez.
- B'nin tahmin ettiği deprem bölgesine özgü ön dönem eğilimi: +0,0538 log/yıl.
- Deprem bölgesinin ön dönem eğiliminin donör plasebo dağılımındaki yüzdeliği (B eğilim katsayısı, ana ön dönem,
  10.000 çekiliş): **+0,0536, %99,94**.
- Güç hatırlatması (§6): A ∧ B kuralının %80 güçle saptayabildiği en küçük artış 0,114 log (%12,1).

### 1.1 Ön dönem eğilimine duyarlılık (Δ^SD basitleştirilmiş sınır, §7; b(M) = 11,3·M)

| M (log/yıl²) | B'nin genişletilmiş aralığı | 0'ı içeriyor mu |
|---|---|---|
| 0,000 | [−0,118; +0,037] | evet |
| 0,005 | [−0,175; +0,094] | evet |
| 0,010 | [−0,231; +0,150] | evet |
| 0,020 | [−0,344; +0,263] | evet |

M* = **0,0000** (B'nin aralığının 0'ı içermeye başladığı M; aralık zaten 0'ı içeriyorsa 0).

### 1.2 Koşullu RI (§5; ön dönem toplamı deprem bölgesinin %50–150'si olan 2963 çekiliş)

| Kestirici | θ_T | %95 RI aralığı | RI p |
|---|---|---|---|
| A | +0,068 | [−0,008; +0,123] | 0,1019 |
| B | −0,055 | [−0,119; +0,053] | 0,4636 |

Karar tablosunu değiştirmez.

### 1.3 Destekleyici: havuzlanmış PPML olay çalışması (A, taban 2022; il kümeli SE, G/(G−1); 11 tedavi kümesiyle aşağı yanlı)

| Yıl | β | SE |
|---|---|---|
| 2017 | −0,273 | 0,065 |
| 2019 | −0,185 | 0,038 |
| 2020 | −0,094 | 0,037 |
| 2021 | −0,088 | 0,028 |
| 2022 | 0 (taban) | — |
| 2023 | −0,052 | 0,036 |
| 2024 | +0,044 | 0,037 |
| 2025 | +0,096 | 0,038 |

İmputasyon A ile havuzlanmış PPML farkı (§4.1): θ_T −0,0016; 2024
−0,0009, 2025 −0,0023.

### 1.4 SDID ağırlıkları (§4.3)

Zaman ağırlıkları: 2017: 0,000 · 2019: 0,000 · 2020: 0,000 · 2021: 0,000 · 2022: 1,000. Birim ağırlıklarının etkin sayısı 1/Σω² = 39,0 (60 donör).
Ağırlıklı ön dönem farkının (deprem bölgesi − Σω·donör, log hız) eğilimi: **+0,0280 log/yıl**; zaman
ağırlıkları 2022'de toplandığından C bu eğilimi düzeltmez (§4.3).

| En büyük 10 donör | ω |
|---|---|
| Bitlis | 0,041 |
| Bolu | 0,040 |
| Yalova | 0,038 |
| Tekirdağ | 0,036 |
| Van | 0,036 |
| Konya | 0,036 |
| Antalya | 0,036 |
| Kütahya | 0,035 |
| Düzce | 0,034 |
| Çorum | 0,030 |

## 2. İkincil sonuçlar (§8; Holm, m = 4)

| Sonuç | Holm kestiricisi | θ_T | %95 RI aralığı | RI p | **Holm p** | Diğer kestirici (Holm dışı) |
|---|---|---|---|---|---|---|
| olum | A | +0,153 (+%16,5) | [−0,053; +0,557] | 0,1516 | **0,3708** | B: +0,126 (plasebo önceden üretilmedi) |
| kaza | B | −0,111 (−%10,5) | [−0,190; +0,009] | 0,0770 | **0,3080** | A: +0,054 (p 0,2912) |
| gig_gun | B | +0,084 (+%8,7) | [−0,023; +0,200] | 0,1236 | **0,3708** | A: +0,031 (p 0,3592) |
| θ_W | B | −0,056 (−%5,4) | [−0,118; +0,036] | 0,2482 | **0,3708** | A: +0,045 (p 0,1122) |

- Kompozisyon kanalı (betimsel, §2): θ_T − θ_W = A +0,023, B +0,001.
- `olum`'da yıl kümesi 2017–2025 (2018 dahil); diğerlerinde 2017 + 2019–2025. `gig_gun` betimseldir (payda `kaza`
  sonuçtan etkilenir). θ_W, sektör yapısı sabit tutulmuş risk etkisidir; θ_T − θ_W kompozisyon kanalının betimsel
  ölçüsüdür.

## 3. Okuma notları

- Sonuç cümlesi plan §4.2 tablosundan mekanik olarak gelir. Yorum bu sayfada yapılmaz; heterojenlik (§9),
  sağlamlık (§10) ve il bazında betimsel tablo `reports/sonuc_saglamlik.md`'de.
- A'nın aralığı paralel eğilim varsayımı altındadır; deprem bölgesinin ön dönem eğilimi plasebo dağılımının %99,9
  yüzdeliğindedir (§5). B'nin doğrusal dışdeğerleme varsayımı ön dönem verisiyle doğrulanamaz.
- Plasebo dağılımı 49 kontrolle kurulur, gerçek analiz 60 kontrolle yapılır (§5).
- İkincillerde: ölüm için güç düşüktür (MDE⁺ ≈ %36); `kaza` bildirim değişimine duyarlıdır; θ_W'de inşaat λ'sı
  2024'te NACE Rev.2.1 geçişi nedeniyle ≈ %1 aşağı yanlı olabilir (§2, §8). Holm sonrası anlamlı ikincil yoktur.
- Plandan sapma: `docs/sapmalar.md`.
