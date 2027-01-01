# Güç analizi: donör içi plasebo dağılımları ve en küçük saptanabilir etki (MDE)

> Ön-analiz planı §5 için, **plan dondurulmadan önce** üretildi. KÖR: yalnız Donör-60 verisi kullanıldı; gerçek
> tedavi illeri (deprem bölgesi) hiçbir hesaba girmedi. Betik: `scripts/plasebo_guc.py`.

- Panel SHA-256 (LF): `d6325c2cbf0652f792782548d501625700cd5323859014f31c9822969c930d5a`
- Sonuç: `kaza_g5p` (5+ gün iş göremezlikli kaza), payda `sigortali`; ön dönem 2017 + 2019–2022, sonra 2024–2025.
- Çekiliş: Donör-60'tan 11'lik sahte tedavi grupları, kalan 49 il kontrol; tohum 20230206.
- MDE: iki yönlü α = 0,05, güç %80, sabit kayma modeli; MDE⁺ = q₀,₉₇₅ − q₀,₂₀, MDE⁻ = q₀,₈₀ − q₀,₀₂₅
  (`tahmin.mde`); log ölçek, parantezde yüzde.

## Tahminciler

- `A_imp`: **A (birincil)** — Poisson imputasyon, eğilimsiz, taban 2022 (tedavi × ön dönem yıl kuklaları)
- `B_imp`: **B (birincil)** — Poisson imputasyon, tedaviye özgü doğrusal eğilim yalnız ön dönemden
- `C_agrega`: **C (eşlik eden)** — SDID, tedavi serisi agrega log(Σy/Σsigortalı), ζ N_tr = 11; 2023 dışarıda
- `A_havuz`: karşılaştırma — havuzlanmış PPML olay çalışması (A'nın v0.1 tanımı)
- `B_havuz`: karşılaştırma — havuzlanmış PPML, eğilim + sonra yıl kuklaları (B'nin v0.1 tanımı)
- `A0_imp`: sağlamlık — imputasyon, taban ön dönem ortalaması
- `C_ilort`: sağlamlık — SDID, tedavi serisi il log hızlarının ortalaması

## Sonuçlar

| Tahminci | Çekiliş | Ortalama | SD | Kritik (üst, q₀,₉₇₅) | MDE (+) | MDE (−) | MDE normal yaklaşım |
|---|---|---|---|---|---|---|---|
| `B_imp` | 10000 | -0,006 | 0,041 | 0,063 | 0,106 (%11,2) | 0,122 (−%11,5) | 0,116 |
| `A0_imp` | 10000 | 0,008 | 0,060 | 0,127 | 0,173 (%18,9) | 0,159 (−%14,7) | 0,167 |
| `A_havuz` | 10000 | 0,002 | 0,032 | 0,065 | 0,092 (%9,6) | 0,086 (−%8,2) | 0,089 |
| `B_havuz` | 10000 | -0,006 | 0,041 | 0,063 | 0,106 (%11,2) | 0,122 (−%11,5) | 0,115 |
| `A_imp` | 10000 | 0,003 | 0,032 | 0,066 | 0,092 (%9,7) | 0,086 (−%8,2) | 0,089 |
| `C_agrega` | 10000 | -0,003 | 0,030 | 0,052 | 0,083 (%8,6) | 0,084 (−%8,1) | 0,084 |
| `C_ilort` | 10000 | -0,005 | 0,059 | 0,102 | 0,157 (%17,0) | 0,174 (−%15,9) | 0,166 |


## Birleşik karar kuralı: A ∧ B

- Sıfır altında boyut (ikisi aynı yönde %5 düzeyinde reddeder): **0,0013**.
- %80 güçle MDE (pozitif): **0,114** log (%12,1).
- Güç (%), pozitif sabit etki τ = 0,05; 0,08; 0,10; 0,12; 0,15 → 16 | 49 | 68 | 84 | 96.
- corr(A, B) = 0,28.

### Plasebo dağılımları arası korelasyon

| | `B_imp` | `A0_imp` | `A_havuz` | `B_havuz` | `A_imp` | `C_agrega` | `C_ilort` |
|---|---|---|---|---|---|---|---|
| `B_imp` | 1,00 | -0,08 | 0,28 | 1,00 | 0,28 | 0,38 | 0,17 |
| `A0_imp` | -0,08 | 1,00 | 0,74 | -0,08 | 0,74 | 0,56 | 0,18 |
| `A_havuz` | 0,28 | 0,74 | 1,00 | 0,28 | 1,00 | 0,89 | 0,27 |
| `B_havuz` | 1,00 | -0,08 | 0,28 | 1,00 | 0,28 | 0,38 | 0,17 |
| `A_imp` | 0,28 | 0,74 | 1,00 | 0,28 | 1,00 | 0,89 | 0,27 |
| `C_agrega` | 0,38 | 0,56 | 0,89 | 0,38 | 0,89 | 1,00 | 0,51 |
| `C_ilort` | 0,17 | 0,18 | 0,27 | 0,17 | 0,27 | 0,51 | 1,00 |

## Okuma notu

- MDE, plasebo dağılımının genişliğinden gelir. Donör içi plasebo, gerçek tedavi grubunun (daha büyük iller, farklı
  bölge) belirsizliğini tam yansıtmayabilir; değiştirilebilirlik varsayımı denetim tur 2'de ele alınır.
- Bu tablodaki sayılar etki tahmini değildir; yalnız tasarımın hangi büyüklükte bir etkiyi yakalayabileceğini gösterir.
