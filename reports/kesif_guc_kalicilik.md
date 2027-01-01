# Keşifsel: eğilim kalıcılığına göre güç ve karar kuralının işletim özellikleri (sapma #11)

**Keşifsel; sonuç görüldükten sonra hesaplanmıştır.** Tur 4 denetimi E-03, E-11.

- Deprem bölgesi ön dönem eğilimi e₁₁ = 0,0536 (plasebo dağılımının %99,94 yüzdeliği).
- Plasebo regresyonu: A = +0,0002 + 0,8195·e, B = −0,0014 −1,5014·e; artık SD 0,0287 / 0,0326.
- Karşılaştırma illerinde ima edilen kalıcılık: A'dan ρ ≈ 0,33, B'den ρ ≈ 0,40.

| ρ | A sapması | B sapması | P(durum 4 \| τ=0) | P(durum 1 \| τ=0) | Durum 1 için %80 güç τ (log) |
|---|---|---|---|---|---|
| 0,00 | +0,000 | −0,134 | 0,514 | 0,019 | 0,227 (%25,5) |
| 0,20 | +0,027 | −0,107 | 0,802 | 0,000 | 0,200 (%22,1) |
| 0,33 | +0,045 | −0,089 | 0,935 | 0,000 | 0,183 (%20,1) |
| 0,39 | +0,052 | −0,082 | 0,968 | 0,000 | 0,175 (%19,1) |
| 0,50 | +0,067 | −0,067 | 0,976 | 0,000 | 0,160 (%17,4) |
| 0,70 | +0,094 | −0,040 | 0,878 | 0,000 | 0,133 (%14,2) |
| 1,00 | +0,134 | −0,000 | 0,511 | 0,030 | 0,093 (%9,7) |

P(durum 4 | τ, ρ):

| ρ \ τ | 0,00 | 0,05 | 0,10 | 0,15 | 0,20 | 0,25 |
|---|---|---|---|---|---|---|
| 0,00 | 0,514 | 0,960 | 0,840 | 0,327 | 0,009 | 0,000 |
| 0,20 | 0,802 | 0,953 | 0,596 | 0,101 | 0,000 | 0,000 |
| 0,33 | 0,935 | 0,873 | 0,388 | 0,020 | 0,000 | 0,000 |
| 0,39 | 0,968 | 0,825 | 0,301 | 0,006 | 0,000 | 0,000 |
| 0,50 | 0,976 | 0,702 | 0,171 | 0,001 | 0,000 | 0,000 |
| 0,70 | 0,878 | 0,397 | 0,022 | 0,000 | 0,000 | 0,000 |
| 1,00 | 0,511 | 0,058 | 0,000 | 0,000 | 0,000 | 0,000 |

Etkisiz ama deprem bölgesi eğilimli bir grupta beklenen değer ve gözlenenin farkı (artıklarla %95 aralık):

- A: beklenen +0,044, fark +0,024, [−0,030; +0,078], p ≈ 0,43
- B: beklenen −0,082, fark +0,027, [−0,039; +0,086], p ≈ 0,41

**Yorum.** Değiştirilebilirlik altındaki MDE (%12,1) eğilim bilinirken geçerli değildir. Eşik eğilimin kalıcılığına bağlı olarak ≈ %10 (tam kalıcılık) ile ≈ %25 (kalıcılık yok) arasında, karşılaştırma illerinde gözlenen kalıcılıkta ≈ %20'dir. Etkisiz bir grupta 'belirsiz' sonuç olasılığı %51–98'dir; kural yanlış pozitife karşı koruyucudur (P(durum 1 | τ=0) ≤ 0,03). Gözlenen durum 4, ρ ne olursa olsun τ ≥ 0,20 log (+%22) ile bağdaşmaz (en büyük olasılık 0,009).
