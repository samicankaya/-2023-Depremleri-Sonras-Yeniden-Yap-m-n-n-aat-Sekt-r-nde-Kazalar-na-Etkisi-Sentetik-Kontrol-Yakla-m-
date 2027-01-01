# Ön dönem tanısı: payda kapsamı ve deprem bölgesi eğilimi (Tablo 1.7)

> Denetim tur 2 (P2-11c, A-02) gereği, **plan dondurulmadan önce** yapıldı. KÖR: yalnız 2019–2022 verisi
> kullanıldı; 2023 sonrası hiçbir hesaba girmedi. Betik: `scripts/tani_tablo17.py`.

## Soru
`kaza_g5p`'de deprem bölgesi depremden önce de donörlerden hızlı artıyordu. Bunun bir kısmı paydanın kapsamından mı
geliyor? Kaza sayısı stajyer/kursiyer ve çırakları içeriyor olabilir (SGK'dan doğrulanamadı), birincil payda
(zorunlu sigortalı) içermiyor. Bu grupların payı deprem bölgesinde daha hızlı arttıysa, birincil paydayla ölçülen hız
yapay olarak yükselir.

## Stajyer + çırak / zorunlu sigortalı (%)

| Grup | 2019 | 2020 | 2021 | 2022 |
|---|---|---|---|---|
| Deprem bölgesi | 12,8 | 17,0 | 17,3 | 21,4 |
| Komşu-10 | 11,4 | 15,0 | 14,7 | 17,9 |
| Donör-60 | 9,3 | 10,8 | 10,6 | 10,7 |

## Deprem bölgesine özgü doğrusal eğilim (log ölçek, yıl başına), 2019–2022

Model: Poisson FE, il ve yıl etkileri + D·(t − 2022); örnek deprem bölgesi + Donör-60. Plasebo: Donör-60'tan
10000 rastgele 11'li grup (tohum 20230206); yüzdelik = plasebo eğilimlerinin deprem bölgesi eğiliminden küçük olan payı.

| Sonuç | Payda | Deprem bölgesi eğilimi | Plasebo ort. | Plasebo SD | Yüzdelik | z |
|---|---|---|---|---|---|---|
| `kaza_g5p` | zorunlu | 0,057 | 0,003 | 0,023 | 99,2 | 2,34 |
| `kaza_g5p` | zorunlu + stajyer + çırak | 0,042 | 0,001 | 0,025 | 93,5 | 1,62 |
| `kaza` | zorunlu | 0,059 | 0,007 | 0,023 | 100,0 | 2,25 |
| `kaza` | zorunlu + stajyer + çırak | 0,042 | 0,005 | 0,021 | 99,5 | 1,74 |
| `olum` | zorunlu | 0,011 | 0,000 | 0,055 | 65,2 | 0,18 |
| `olum` | zorunlu + stajyer + çırak | -0,006 | -0,002 | 0,054 | 52,0 | -0,07 |

## Okuma
- Geniş paydayla eğilimin küçülmesi, ön dönem eğiliminin ne kadarının payda kapsamından gelebileceğinin **üst
  sınırıdır** (kazaların bu grupları tamamen içerdiği varsayımı altında).
- 2017 bu tanıda yok (Tablo 1.7 2019'da başlar); ana ön dönem 2017 + 2019–2022'dir.
