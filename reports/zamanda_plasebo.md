# Zamanda plasebo: sahte tedavi yılı 2021

> Denetim tur 2 (P2-14). **Plan dondurulmadan önce**, yalnız 2017–2022 verisiyle (2018 hariç) yapıldı; 2023 ve
> sonrası yüklenmedi. Betik: `scripts/zamanda_plasebo.py`.

- Sahte ön dönem 2017, 2019, 2020 (A'da taban 2020); sahte sonra dönem 2021–2022; θ = 2021–22 ortalaması.
- Kestiriciler plan v0.2 ile aynı: A ve B Poisson imputasyon, C SDID (agrega tedavi serisi).
- RI: Donör-60'tan 11'li çekilişler (tohum 20230206); C için çekiliş sayısı süre nedeniyle daha az.
- Gerçek bir etki beklenmez. Anlamlı bir θ, ön dönem eğiliminin kestiriciye sızdığını gösterir.

| Kestirici | Deprem bölgesi θ (sahte) | Çekiliş | Plasebo SD | Yüzdelik | RI p | %95 RI aralığı |
|---|---|---|---|---|---|---|
| A | 0,052 | 10000 | 0,049 | 81,7 | 0,3672 | [-0,048; 0,135] |
| B | -0,022 | 10000 | 0,055 | 36,4 | 0,7277 | [-0,138; 0,082] |
| C | 0,105 | 2000 | 0,045 | 91,5 | 0,1719 | [-0,030; 0,144] |

## Okuma
- B yalnız 3 ön dönem noktasından eğilim kurar; betimsel.
