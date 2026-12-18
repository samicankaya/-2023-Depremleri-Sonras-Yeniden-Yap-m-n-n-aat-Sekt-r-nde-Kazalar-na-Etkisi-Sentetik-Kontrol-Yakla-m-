# Tur 1 — Hakem raporu: üç uzman denetiminin çapraz doğrulaması

**Hakem:** kıdemli istatistik hakemi (resmî istatistik, nedensel çıkarım, tekrarlanabilir araştırma)
**Tarih:** 2026-12-18
**Girdiler:** `reviews/tur1_resmi_istatistik.md` (R-01…R-15), `reviews/tur1_nedensel.md` (N01…N22), `reviews/tur1_kod.md` (K01…K25); `data/processed/panel_il_yil.csv` (SHA-256 LF `43df0893…`), ham SGK yıllıkları `data/raw/<yıl>/`, `docs/veri_sozlugu.md`, `docs/proje_plani.md`, `git diff HEAD -- src scripts`.
**Yöntem:** Uzmanların en önemli 15 iddiası, uzman betikleri kullanılmadan, panelden ya da ham Excel hücrelerinden yeniden hesaplandı. Poisson FE için kendi IRLS uygulamam kullanıldı (il ve yıl sabit etkileri, il kümeli sandviç SE). statsmodels kurulu olmadığı için paket kurulmadı. Bir birincil web kaynağı açıldı: Resmî Gazete 08.02.2023, sayı 32098, PDF.
**Betikler (geçici):** `<geçici-klasör>/hakem/` (`h1.py` … `h25.py`, `pfe.py`).
**Kapsam:** Kod ya da veri değiştirilmedi.

---

## 1. Hüküm

1. Panel ham kaynaklara **sayısal olarak sadık**: 15 iddianın hiçbirinde okuma hatası çıkmadı. Uygulanan kod düzeltmeleri de yeterli. Panel SHA'sını yeniden ürettim (`43df0893…`, LF baytları) ve pytest temiz geçti.
2. Ancak panel bugünkü hâliyle **nedensel analize hazır değil**. Engel tanım ve tasarım kararları; dört tanesi Faz 2'den önce kapanmalı:
   - (i) 2016 paydası revize edilmemiş. Ana ön dönem 2017–2022 olmalı.
   - (ii) `ohal` değişkeni yanlış adlandırılmış. Resmî OHAL 10 ildir, Elazığ dahil değil; birincil kaynaktan doğruladım.
   - (iii) 2018 şiddet kırılımı ve 2025 NACE Rev.2.1 kırılması panelde işaretli değil.
   - (iv) Birincil sonuç ve tahmin hedefi ön-kayda alınmamış.
3. Uzmanların ana tasarım bulguları sağlam: `kaza` ve `kaza_g5p`'de ön dönem eğilimi var, `olum` ise paralel. Toplam ölüm etkisinin büyük kısmı inşaat payındaki artıştan geliyor, kompozisyon standardize edilince etki sıfıra yakın. Bu sonuçların hepsini yeniden ürettim.
4. Bu yüzden proje şu soruyu yanıtlayabilir: **"Deprem ve yeniden yapım, kayıtlı işçi başına iş kazası ölüm riskini (toplam etki) artırdı mı; artış sektör içi riskten mi, kompozisyondan mı geliyor?"**
5. Proje başlığındaki iki iddia mevcut veriyle doğrudan ölçülemiyor:
   - **"İnşaat sektöründe kazalar":** il × sektör kaza tablosu yok.
   - **Klasik il bazlı sentetik kontrol:** il bazında uygulanması savunulamaz.
6. Koşullar sağlanırsa panel Faz 2'ye geçebilir. Koşullar: Bölüm 4'teki P0 eylemleri ve Bölüm 5'teki kararlar.

---

## 2. Doğrulama tablosu

Karar ölçeği:
- **DOĞRULANDI**: sayı birebir ya da yuvarlama düzeyinde tuttu.
- **KISMEN**: yön ve sonuç tuttu, sayı ya da gerekçenin bir kısmı tutmadı.
- **REDDEDİLDİ**: iddia ya da kanıtı yanlış.
- **DOĞRULANAMADI**: elimdeki kaynakla sınanamadı.

| # | İddia (ID, uzman) | Yeniden üretimim | Karar |
|---|---|---|---|
| 1 | **R-01** (resmî), N16: 2016 `sigortali` stajyer/kursiyer içeriyor; revize il değerleri Tablo 1.10'da | Panel Σ2016 = 13.775.188. B1 2025 Tablo 1.10 Σ2016 = 13.415.843. Fark 359.345, B1 2025 Tablo 1.2 "Stajyer ve kursiyer 2016" ile birebir aynı. Revize il serisi B1 2019, 2020 … 2025 Tablo 1.10'da var (Adana 2016 = 291.988). 2016'da 81/81 ilde fark var: Ankara −%10,88, Ardahan −%10,81, Van −%10,78, Kilis −%9,27, Şanlıurfa −%5,34. Tablo 1.10 ile panel 2017 ve 2019–2025'te 0 farklı. 2016 `isyeri` değişmemiş (Adana 39.616, iki kaynakta aynı). | **DOĞRULANDI** |
| 2 | **R-11** (resmî): 2018'de plaka 12/13 arasında ±2 | Tablo 1.10 − panel, 2018: Bingöl +2, Bitlis −2. Diğer yıllarda fark yok. | **DOĞRULANDI** |
| 3 | **R-02** (resmî), N05: 2023 EYT kırılması | Ulusal 2022→23: −926.571. OHAL dışı 70 ilde medyan −%6,02, en düşük −%17,2 (Hakkari), en yüksek +%1,2. 2021→22 medyanı +%6,93. Yaşlılık aylığı alan 6.275.341 → 8.087.506 (B1 2025 Tablo 1.2). **N05'teki "70 donörün 69'unda düşüş" yanlış: düşüş 67/70 ilde.** | R: **DOĞRULANDI**; N'nin 69/70 sayısı: **REDDEDİLDİ** (küçük, sonucu etkilemiyor) |
| 4 | **R-03** (resmî), N14: 2018 şiddet kırılımı | Ulusal `kaza_g5p`: 118.410 / **56.975** / 112.802 (2017/18/19). "Çalışır" payı 2018'de %80,6 (diğer yıllar %51–61). 5+ gün payı %13,2 (diğer yıllar %22–35). İl oranı g5p₂₀₁₈ / ort(2017, 2019): 0,27–3,45, medyan 0,47. | **DOĞRULANDI** |
| 5 | **R-04** (resmî) ve **N03** (nedensel): 2023 Şubat fazla ölümü | Tablo 3.1.13 (2016–2025 aylık seriler okundu). Şubat 2023 = 221; diğer 11 ayın ortalaması 158,6. Şubat / diğer aylar oranı (2023 hariç 9 yıl): ort. 0,844, aralık 0,718–1,048 → beklenen 134, **fazla 87 (55–107)**. Gün sayısına göre düzeltilmiş (28/30,6): fazla 76. Ocak–Mart ortalamasına göre: 73,5. N'nin 62'si Şubat'ın 28 gün olmasını ve mevsimselliği yok sayıyor, aşağı yanlı. OHAL 2023 fazlası (donör büyümesiyle ölçeklenmiş, 70 donör): 319 − 248,7 = **70**. | R: **DOĞRULANDI**; N: **KISMEN** (62 aşağı yanlı, 74 savunulabilir) |
| 6 | **N01** (nedensel): `kaza`da ön dönem eğilimi | Havuzlanmış log hız farkı (OHAL − Donör-60) 2016…2022: −0,746, −0,718, −0,713, −0,660, −0,510, −0,481, −0,471 → eğim +0,054/yıl (birebir). Poisson, 2017–25, offset sigortalı: 2024–25 statik etki **+0,161 (0,043)** (N: +0,176). OHAL doğrusal eğilimi eklenince **−0,112 (0,045)** (N: −0,102). `kaza_g5p` (2018 hariç) için +0,183 → −0,052, N ile birebir. Farklar N'nin ön dönem seçiminden kaynaklanıyor. | **DOĞRULANDI** (sayılar ±0,015) |
| 7 | **N02** (nedensel): ölüm artışını kompozisyon açıklıyor | İnşaat payı 2022 → 2025: OHAL %12,5 → %21,4; Ağır-4 %12,3 → %34,6; Donör-60 %9,8 → %11,0. Ulusal inşaat ölüm RR'si (Tablo 3.1.2, 41–43 / diğer; her yıl ham hücreden): 2017 3,34 · 2019 4,75 · 2022 3,31 · 2023 2,93 · 2024 3,01 · 2025 3,04. Poisson `olum`, 2017–25, 2023 ayrı katsayı: offset sigortalı **+0,150 (0,079)**; offset E(RR=3,2) **+0,009 (0,064)**; offset E(yıla özgü ulusal RR) **+0,023 (0,064)**. Ağır-4: +0,298 (0,040) → −0,008 / +0,014. Spearman(hasar, Δlog sigortalı) = 0,927; Spearman(hasar, Δinşaat payı) = 0,836. | **DOĞRULANDI** |
| 8 | **N17** (nedensel): ölüm için randomizasyon p ≈ 0,010 | 1.000 çekiliş (60 donörden rastgele 11, tohum 20230206), ön-kayıt biçimindeki model. Toplam etki: θ = 0,150, plasebo sd 0,060, **iki yönlü p = 0,027**. Sektör içi (E_std): θ = 0,023, **p = 0,63**. OHAL-10 (Elazığ tamamen dışarıda): θ = 0,182, p = 0,023; E_std θ = 0,044, p = 0,40. Plasebo dağılımı sola çarpık (%2,5–97,5: −0,15 / +0,09). | **KISMEN** (anlamlılık yönü aynı; N'nin p'si farklı bir statik modelden geliyor) |
| 9 | **N16**, ölüm paralel eğilimi (N §2.4) | Olay çalışması `olum` (ref 2022): 2017 −0,014; 2018 −0,019; 2019 −0,020; 2020 −0,017; 2021 +0,034; **2016 −0,184** (0,142). Eğilim terimi +0,003 (0,021). 2016'nın sapması R-01 (payda) ve R-09 (ölüm tanımı) ile uyumlu. | **DOĞRULANDI** |
| 10 | **N08** (nedensel): Elazığ ön dönemde tedavi görmüş | Elazığ 2019→20: sigortalı 66.764 → 91.960 (+%37,7), inşaat 9.538 → 30.875 (3,24×). Ek bulgu: şok geçici (inşaat 2021'de 18.290, 2022'de 15.031) ve 2023 sonrası Elazığ'da inşaat patlaması yok (15.422 → 17.809). Malatya 2020: sigortalı +%12,3, inşaat +%52,2. | **DOĞRULANDI** |
| 11 | **R-07** (resmî): resmî OHAL 10 il, Elazığ yok | Resmî Gazete 08.02.2023, sayı 32098, PDF'i doğrudan okundu: "Karar Sayısı: 6785 … Adana, Adıyaman, Diyarbakır, Gaziantep, Hatay, Kahramanmaraş, Kilis, Malatya, Osmaniye ve Şanlıurfa illerinde 8/2/2023 … saat 01.00'dan itibaren üç ay süreyle". Elazığ yok. R'nin alomaliye.com'a dayanan alıntısı birincil metinle aynı. Elazığ Valiliği açıklaması (R'de arama özetinden) **doğrulanamadı**, ama karar metni zaten yeterli. | **DOĞRULANDI** (birincil kaynak) |
| 12 | **R-13** (resmî): "NACE Rev.2.1, 41–43'ü etkilemiyor; Tablo 1.16 (Rev.2) ile birebir aynı" | B1 2025 Tablo 1.16'nın başlığı "NACE Rev. 2" diyor, ama **satırları Rev.2.1**: 41 yeni adıyla, 45 yok, 95 "…motorlu kara taşıtlarının…" birleşik. Yani iki tablo aynı sınıflamayla kodlanmış ve eşitlik **döngüsel**, kırılma olmadığını kanıtlamaz. | **REDDEDİLDİ** (kanıt geçersiz) |
| 13 | **K07** (kod): 2025'te `insaat_*` tanım kırılması olabilir | SGK'nın kendi alt sınıf listesi kırılmayı gösteriyor. B3 2023 Tablo 3.1.1: "41.1 İnşaat projelerinin geliştirilmesi" 41 altında. B3 2024 ve 2025 Tablo 3.1.1: "68.12 **Yapı projelerinin geliştirilmesi**" 68 altında. Yani 41.10, Rev.2.1'de 68'e taşınmış. Ölçü: ulusal NACE 68 sigortalısı 2024'te −%0,5, 2025'te +%14,2 (155.009 → 177.020). Trend üstü sıçrama ≈ 19,0 bin, ulusal `insaat_sigortali`nın **%0,9'u**. Bu sıçramanın inşaat payına oranı OHAL illerinde %0,3–1,3 (Kilis %3,9), OHAL dışı medyanda %0,5. Ek: **kaza/ölüm sektör tabloları (B3) 2024 yıllığında**, sigortalı tablosu (B1 1.11) **2025'te** Rev.2.1'e geçmiş. | **DOĞRULANDI** (kırılma gerçek ama küçük ve büyük ölçüde farklılaşmamış; 68 sıçramasının tamamının 41.10 olduğu bir **çıkarım**) |
| 14 | **R-05** (resmî): "payda genişletmesi için il kırılımı bulunamadı"; **N04**: Tablo 1.7 kullanılabilir | B1 2019–2025'te **Tablo 1.7 il × sigortalılık türü var** (stajyer-kursiyer, çırak). "Zorunlu" sütunu paneldeki `sigortali` ile %100 eşit. 2016–2018 yıllıklarında başlık aramasıyla bulunamadı. Stajyer + çırak / zorunlu oranı: OHAL 2019 %12,0 → 2022 %21,4 → 2025 %19,5; Donör-60 %9,3 → %10,7 → %11,3; Ağır-4 %14,5 → %21,6 → %14,9. **Ön dönemde farklılaşan bir payda-kapsam eğilimi var.** Aktif 4/1-a paydasıyla `kaza` ES 2019 katsayısı −0,199'dan −0,158'e iniyor (eğilimin ~%20'si); `olum` değişmiyor. Payın stajyer/çırak içerdiği hâlâ **doğrulanamadı**. 14–17 yaş satırları (Tablo 3.1.8, ilk sütun) 2020 → 2025 ≈ 7,4 kat, R'nin 7,1 katıyla uyumlu (sütun tanımını tam çözmedim). | R'nin "il kırılımı yok" iddiası: **REDDEDİLDİ**; N04: **DOĞRULANDI** |
| 15 | **K10** (kod): OHAL dışı 4 ilde 839 kura konutu | 164 + 288 + 89 + 298 = 839. 1000 kişi başına: Tunceli **3,53**, Bingöl 0,31, Sivas 0,26, Kayseri 0,20. Karşılaştırma için Adana 5,31, Şanlıurfa 6,18. Dört ilin dördü de N11'in birinci halka komşu listesinde. | **DOĞRULANDI** |
| 16 | **R-12** / N21: OHAL ölümü 2023, 2024 ve 2025'te 319 | Panel: 319 / 319 / 319, il dağılımları farklı. | **DOĞRULANDI** |
| 17 | K04/K06 düzeltmesinin yeterliliği | Panel SHA-256 (LF) yeniden hesaplandı: `43df0893…`, kalite raporundakiyle aynı. CSV tam hassasiyetli. pytest tümü geçti (CSV gidiş-dönüş, mutasyon, yanlış yıl, `_num`, manifesto, aykırı kuralı, OHAL doz testleri dahil). | **DOĞRULANDI** |
| — | R-09: 2016/2017 ölüm tanımı farklı | 2016 metaverisi ve dipnotları açılmadı. | **DOĞRULANAMADI** |
| — | R §5(b): Tablo 1.11 Aralık stoku | Yalnız ikincil kaynakla (alomaliye) gösterilmiş; SGK aylık bülteni açılmadı. | **DOĞRULANAMADI** |
| — | K25: ESAW "ciddi kaza" = g4 + g5p | SGK metaverisi (B3 2023, Metaveri İK) ESAW için "3 günden fazla = en az 4 gün, kaza günü hariç" diyor. SGK'nın "4 gün" sütununa kaza gününün dahil olup olmadığı tablo dipnotundan çözülemedi. | **DOĞRULANAMADI** |

---

## 3. Çelişkiler ve çözümleri

### 3.1 Payda (R-01, R-02, R-05, N04–N06, N16)
- **Uzmanlar arasında gerçek bir çelişki yok, vurgu farkı var.**
  - R, 2016'yı Tablo 1.10 ile düzeltmeyi öneriyor.
  - N, ön dönemi 2017'den başlatmayı öneriyor.
  - İkisi birlikte uygulanmalı.
- **2016 düzeltilebilir mi?** Kısmen.
  - `sigortali` ve oranlar: evet. B1 2019+ Tablo 1.10'da il düzeyinde revize 2016 var (doğrulama #1).
  - `isyeri`: düzeltme gerekmiyor.
  - `insaat_sigortali` ve `insaat_payi`: hayır. İl × NACE için revize 2016 bulunamadı. Yalnız il oranıyla ölçekleme yapılabilir, bu da bir varsayım.
  - Ölüm tanımı farkı (R-09) ve ölüm ES'deki 2016 sapması (−0,184) ayrıca 2016'yı riskli kılıyor.
- **Karar:**
  - Panel `sigortali` serisini tek kaynaktan, **B1 2025 Tablo 1.10**'dan almalı. Bu R-01 ile R-11'i birlikte çözer; 2017–2025'te değer zaten aynı.
  - **Ana ön dönem 2017–2022.** 2016 yalnız sağlamlık analizinde kullanılır; o da düzeltilmiş `sigortali` ve ölçeklenmiş inşaat payı varsayımıyla.
- **2023 EYT kırılması:**
  - Ortak kısmı yıl sabit etkileri soğurur.
  - İller arası farklı kısmı soğurmaz, ve kırılma kalıcı (2024–25'e taşınıyor). Yani "2023'ü dışarıda bırakmak" bunu çözmez.
  - Ana payda zorunlu sigortalı kalır. Yanına şu sağlamlıklar önceden kayda alınır: (a) offset yerine log(sigortalı) kontrolü; (b) **aktif 4/1-a** paydası (Tablo 1.7, 2019–2025); (c) nüfus paydası; (d) mümkünse aylık ortalama sigortalı.
- **Kapsam uyumsuzluğu (R-05 / N04):**
  - Bu turda en çok hafife alınan bulgu bu.
  - Stajyer + çırak payı OHAL'de donörlerin iki katı ve 2019–2022'de farklılaşarak arttı (doğrulama #14).
  - Payın bu grupları içerdiği doğrulanırsa, `kaza` ön dönem eğiliminin bir kısmı yapaydır.
  - Ölüm bundan pratikte etkilenmiyor. Bu, `olum`'u birincil sonuç yapmak için ek bir gerekçe.

### 3.2 Sonuç değişkeni (R-03, N01, N14, R-06)
- **R ile N aynı yönde.** R "`kaza_g5p` (2018 hariç) ya da `olum`" diyor; N "`olum` birincil, `g5p` ikincil" diyor.
- `kaza_g5p`'de 2018 kırılması dışında da ön dönem eğilimi var (+0,041/yıl; ES 2017 −0,273 → 2021 −0,088). Statik etki ile eğilimli etki işaret değiştiriyor (+0,183 / −0,052). Bu yüzden R'nin "ana sonuç `kaza_g5p` olabilir" önerisi **reddedilir**.
- **Karar:** Birincil sonuç `olum`. İkincil: `kaza_g5p`, `kaza`, `olum_kaza_1000`. Kaza değişkenleri "bildirilen kaza" diye adlandırılır ve eğilimli/eğilimsiz iki tahmin ile Rambachan–Roth duyarlılığı verilir.
- **2018 için NA mı, ayrı değişken mi?** Ham sayımlar panelde **olduğu gibi kalmalı**; panelin değeri kaynağa sadakat. Bunun yanında:
  - (a) Türetilmiş analiz değişkenleri `kaza_g5p_100k` ve `gig_gun_kaza` 2018'de NA yapılmalı.
  - (b) `siddet_kirilim` (0/1; 2018 = 1) bayrak sütunu eklenmeli.
  - (c) Veri sözlüğüne not düşülmeli.
  - Böylece ham değer kaybolmaz, oranlar da yanlışlıkla kullanılamaz.

### 3.3 Tedavi grubu (R-07, N07, N08)
- **Gerçek bir çelişki var.**
  - N "birincil 11 il, çünkü politikayla tanımlı" diyor.
  - Ama politika tanımı **10 il**: Karar 6785 (RG 32098). Bunu birincil kaynaktan doğruladım.
  - N'nin kendi gerekçesi ("araştırmacı serbestliği yok") OHAL-10'u destekliyor.
- **Elazığ:**
  - 2020 Sivrice depremiyle ön dönemde tedavi görmüş (+%38 sigortalı, 3,2× inşaat).
  - 2023 sonrasında inşaat artışı yok.
  - 2023 dozu orta düzeyde (kura 25,1/1000).
  - Bu durumda Elazığ ne temiz bir tedavi birimi ne de geçerli bir donör.
- **Karar:**
  - `ohal` = resmî 10 il (Karar 6785).
  - Yeni değişken `deprem11` = OHAL-10 + Elazığ (SBB 11 il tanımı).
  - **Ana tedavi grubu OHAL-10.** Elazığ hem tedavi hem donör havuzundan çıkar. `deprem11` sağlamlık analizi olarak raporlanır, Elazığ 2020 ayrı vaka olarak verilir.
  - Plan §4'teki "11 il, OHAL kapsamı" ifadesi düzeltilmeli.
  - Sonuç bu seçime duyarlı değil: θ_toplam 11 ilde 0,150 (p 0,027), 10 ilde 0,182 (p 0,023).

### 3.4 Deprem anı ölümleri (R-04 ve N03)
- İki tahmin aynı büyüklüğü farklı referanslarla ölçüyor: ulusal Şubat fazlası.
  - R: 87 (mevsim düzeltmeli).
  - N: 62 (düz ortalama) ile 74 (Ocak–Mart).
- Düz ortalama Şubat'ın kısa ve mevsimsel olarak düşük olmasını yok saydığı için aşağı yanlı. Doğru aralık **≈ 75–87** (tam aralık 55–107).
- OHAL'in 2023 yıllık fazlası ≈ 66–70. Yani **OHAL'in 2023 artışının tamamı deprem anı ölümleriyle açıklanabilir.**
- Fazlanın bir kısmı OHAL dışında sicilli işyerlerine yazılmış olabilir (İstanbul 2023'te +97). Bu nedenle il bazında düşme yapmak **doğrulanamaz**.
- **Karar:** Uzmanların ortak tasarımı onaylanır:
  - 2023 ayrı katsayı ("akut faz"; raporlanır, ana etkiye girmez). Ana etki 2024–2025.
  - Duyarlılık: 2023'ten 75 ve 87 ölüm düşülmüş iki seri; bu yalnız sınır analizi.
  - SGK'dan il × ay ölüm tablosu istenir.

### 3.5 Kompozisyon ve tahmin hedefleri (N02)
- Yeniden ürettim (doğrulama #7). Sonuç RR seçimine duyarlı değil: sabit 3,2 ile +0,009, yıla özgü ulusal RR ile +0,023.
- **Uyarılar:**
  - (i) Ulusal sektör hızları OHAL'i de içeriyor. OHAL, 2025'te ulusal inşaat sigortalısının **%20,6**'sı. Bu, θ_W'yi sıfıra doğru çeker. Sektör × il kaza verisi olmadığı için OHAL dışı ulusal hız hesaplanamıyor.
  - (ii) Yalnız iki sektör (inşaat / diğer) var. Madencilik gibi yüksek riskli sektörler yıl etkisi ve il etkisi dışında kalıyor.
  - (iii) θ_W nedensel bir aracılık (mediation) parametresi değil. Bir standardizasyon ayrıştırmasıdır ve şu varsayımı yapar: deprem bölgesindeki inşaat işçisinin riski, aynı yılın ulusal inşaat riskine eşittir (karşı-olgusal altında).
  - (iv) Kaza sonuçları için ölüm RR'si kullanılamaz; kaza RR'si ayrıca Tablo 3.1.1'den çekilmeli.
- **Tahmin hedefleri:**
  - **θ_T (toplam etki, birincil):** OHAL illerinde 2024–25'te sigortalı başına ölüm hızının, depremsiz karşı-olgusala oranı (log). Sektör bileşimindeki deprem kaynaklı kayma bu etkinin parçasıdır. Model: Poisson FE, offset log(sigortalı).
  - **θ_W (sektör içi risk, anahtar ikincil):** Aynı model, offset log(E_std). E_std = Σ_s sigortalı_{s,i,t} × r_{s,t}; r_{s,t} ulusal sektör-yıl ölüm hızı. Sektörler: en az inşaat / diğer; tercihen madencilik 05–09, imalat, ulaştırma, tarım. RR = 2,5 / 3,2 / 4,0 ve ön dönem ortalaması RR ile duyarlılık.
  - **θ_C (kompozisyon payı, betimsel):** θ_T − θ_W. Ayrı hipotez testi yapılmaz.
  - **Ek ölüm sayısı (politika yükü):** Offset'siz sayım modeli ya da θ_T × beklenen ölüm. Yalnız raporlama içindir.
- **Yorum kuralı (ön-kayıt):**
  - θ_T > 0 ve θ_W ≈ 0 ise: "artış, işgücünün tehlikeli sektöre kaymasından".
  - θ_T > 0 ve θ_W > 0 ise: "sektör içi risk de arttı".
  - Bugünkü veride ilk durum görülüyor. Bu bulgu "iş güvenliği bozuldu" değil, "yeniden yapım daha çok kişiyi riskli işe soktu" diye raporlanmalı.

### 3.6 Yöntem ve başlık (N09, N10, N17; plan §6.1)
- N'nin il bazlı SCM eleştirisi doğru: J = 60 ≫ T0 = 6, ölüm sayıları küçük (Kilis ön dönem ortalaması 1,2/yıl), il başına en küçük p 1/61. Havuzlanmış Poisson FE ile randomizasyon çıkarımını (RI) yeniden ürettim (doğrulama #8). Çözünürlük sorunu yok.
- **Sentetik kontrol tümden bırakılmamalı.** Havuzlanmış OHAL agregası (tek birim, yılda ≈ 180–320 ölüm) için **SDID** ya da augmented SCM teknik olarak uygun ve tasarımın "sentetik kontrol ailesi" ayağı olabilir.
- **Net öneri:**
  - **Birincil çıkarım:** Poisson FE olay çalışması + randomizasyon çıkarımı.
  - **Önceden belirlenmiş eş tahminci:** havuzlanmış SDID.
  - **Betimsel:** il bazlı SCM (kısıtlı donör, demeaned, Kilis hariç).
  - **Başlık değişmeli.** Mevcut başlık iki ayrı yanlış beklenti yaratıyor: "İnşaat Sektöründe Kazalar" (il × sektör kaza verisi yok) ve "Sentetik Kontrol Yaklaşımı" (ana çıkarım SCM değil). Önerilen başlık: *"2023 Depremleri Sonrası Yeniden Yapımın İş Kazası Ölümlerine Etkisi: Sentetik Fark-içinde-Farklar ve Poisson Olay Çalışması"*. SGK'dan il × NACE kaza verisi gelirse "inşaat sektörü" başlığa geri dönebilir.
  - GitHub depo adının değişmesi kullanıcı kararı (Bölüm 5).

### 3.7 NACE Rev.2.1 (K07 ve R-13)
- **K07 haklı.** R-13'ün kanıtı döngüsel (doğrulama #12–13). SGK'nın kendi 2024–25 B3 alt sınıf listesi, "yapı projelerinin geliştirilmesi"nin 41'den 68.12'ye taşındığını gösteriyor. Bu, Rev.2.1 hakkındaki genel bilgimle de tutarlı. Ancak EU 2023/137 karşılık tablosunu bu turda açmadım; ayrıntılı eşleme **doğrulanamadı**.
- **Büyüklük:** ulusal inşaatın ≈ %0,9'u. İller arasında farklılaşma küçük (OHAL %0,3–1,3; Kilis %3,9, küçük taban).
- **Etki:** 2025 `insaat_payi` ≈ %1 göreli aşağı kayıyor. θ_W'ye etkisi ihmal edilebilir, ama işaretlenmeli.
- **İkinci kırılma:** B3 sektör tabloları 2024'ten itibaren Rev.2.1. Bunun ulusal inşaat ölüm serisine etkisi yok denecek kadar az; 41.1'de 2023'te 2 ölüm var.
- **Karar:**
  - Panele `nace_rev_b1` sütunu eklenir (2016–2024 "2", 2025 "2.1").
  - Veri sözlüğüne not düşülür.
  - Sağlamlık: 2025 `insaat_sigortali` 68 sıçramasıyla düzeltilmiş (üst sınır) ve 2025 hariç.
  - B1 2025 Tablo 1.16'nın "Rev.2" başlığının hatalı olduğu not edilir.

### 3.8 OHAL dışı kura konutu (K10, K22)
- 839 konut doğrulandı. Tunceli'nin dozu (3,53/1000) Hafif-3 illeriyle aynı mertebede; diğer üçünde ihmal edilebilir.
- Dört il de birinci halka komşu, yani Donör-60'ta zaten yok.
- **Karar:**
  - (a) Değerler panele girmeli. `kura_konut` ve `kura_konut_1000` bu illerde 0 değil gerçek değer taşımalı, `hasar_*` 0 kalmalı. 839 sabit sayısı koddan kalkmalı ve CSV'ye 4 satır eklenmeli.
  - (b) Bu 4 il her donör havuzundan çıkar, 70 donörlü sağlamlık analizi dahil.
  - (c) Doz değişkenlerinin zamanla sabit (kesitsel) olduğu sözlüğe yazılır.

### 3.9 Uygulanan kod düzeltmelerinin yeterliliği
- K01–K06, K09, K11–K14 ve K16–K19 düzeltmeleri amaca uygun ve testlerle korunuyor. SHA yeniden üretilebilir, CSV tam hassasiyetli, mutasyon ve yanlış yıl testleri var.
- **Açık kalanlar:**
  - K07: yalnız BİLGİ kaydı, panelde sütun yok.
  - K08: Ek-9 2016 notu.
  - K10/K22: 839.
  - K15: kilit dosyası.
  - K20: kapsam kalıbı.
  - K21: bağımsız ulusal toplam (Tablo 3.1.1 ile).
  - K24.
  - K25: ESAW tanımı.
  - Raporun git alanı hâlâ `301883b+değişiklik`. Panel commit'ten sonra yeniden üretilmeli.

---

## 4. Eylem listesi (öncelik sırasıyla)

**KOD** = veri hattında yapılacak. **KULLANICI** = kullanıcının vermesi gereken karar ya da edinmesi gereken veri. **YÖNTEM** = Faz 2–3'te yapılacak.

| Öncelik | ID | Eylem | Kim | Kabul ölçütü |
|---|---|---|---|---|
| P0 | H-01 (R-01, R-11, N16) | `sigortali` 2016–2025'i B1 2025 Tablo 1.10'dan oku. Tablo 1.11 il toplamıyla çapraz kontrol (2017–2025 fark = 0; 2018 ±2 bilgi kaydı). Bağımlı oranları yeniden hesapla. | KOD | Σ2016 = 13.415.843; Σ2017 = 14.477.817; Adana 2016 = 291.988; yeni altın değer testleri geçer. |
| P0 | H-02 (R-07, N08) | `ohal` = Karar 6785'teki 10 il; yeni `deprem11` (+Elazığ). Sözlüğe kaynak olarak "RG 08.02.2023 / 32098, CK 6785" yazılır. `tedavi` ve `kismi_tedavi` `ohal`'den türetilir. Plan §4 düzeltilir. | KOD + KULLANICI (onay) | `ohal==1` için 10 il, Elazığ = 0; `deprem11==1` için 11 il; ZORUNLU kontrol "OHAL ili = 10" ve "deprem11 = 11". |
| P0 | H-03 (R-03, N14) | Ham `kaza_g*`, `kaza_calisir`, `gig_gun*` olduğu gibi kalır. `siddet_kirilim` (2018 = 1) eklenir; `kaza_g5p_100k` ve `gig_gun_kaza` 2018'de NA. Aykırı/kırılma taraması ulusal pay serilerine de uygulanır. | KOD | 2018'de 81 il için oranlar NA; sözlükte not var; kalite raporunda "2018 şiddet kırılımı" başlığı. |
| P0 | H-04 (K07, R-13) | `nace_rev_b1` sütunu eklenir. 41/42/43/45/68/95 etiketleri yıllar arasında karşılaştırılır, değişirse UYARI. Ulusal NACE 68 serisi bilgi kaydı olarak raporlanır. Sözlüğe "2025: 41.10 → 68.12 (≈ %0,9)" notu. | KOD | 2025 satırlarında "2.1"; kalite raporunda 68 sıçraması (≈ 19 bin) görünür. |
| P0 | H-05 (N22) | Ön-analiz planı (OSF ya da depo içinde tarihli dosya) Bölüm 6'daki spesifikasyonla, **ilk tahminden önce** kaydedilir. Görülmüş sonuçlar beyan edilir: bu rapor ve N raporu. | KULLANICI + YÖNTEM | Tarihli, hash'li plan dosyası; birincil hipotez tek. |
| P1 | H-06 (N02, N20) | Ulusal sektör-yıl kaza ve ölüm sayıları (Tablo 3.1.1/3.1.2; 2016 Tablo 3.18) ve il × sektör grubu sigortalı payları (Tablo 1.11) ayrıştırılır. Gruplar: inşaat 41–43, madencilik 05–09, imalat 10–33, ulaştırma 49–53, diğer. Rev.2 / 2.1 eşlemesi not edilir. | KOD | Σ sektör ölümü = ulusal ölüm (ör. 2023 = 1.966); inşaat ölümü 2022 = 422, 2024 = 552; il grup payları toplamı = 1. |
| P1 | H-07 (R-05, N04) | B1 2019–2025 Tablo 1.7'den il × {zorunlu, stajyer-kursiyer, çırak, aktif 4/1-a} ayrıştırılır. 2016–2018 için eşdeğer tablo aranır. | KOD | "Zorunlu" sütunu = `sigortali` (%100); OHAL stajyer + çırak payı 2022 = %21,4. |
| P1 | H-08 (K10, K22) | 4 il kura konutu CSV'ye eklenir, 839 sabiti koddan silinir. Bu iller doz sütunlarında gerçek değer taşır; `donor_disi` bayrağı eklenir. Sözlüğe "zamanla sabit" notu. | KOD | Tunceli `kura_konut` = 298; Σ kura = 433.667; kodda 839 yok. |
| P1 | H-09 (K21) | Bağımsız ulusal toplam kontrolü: Tablo 3.1.1 ve 3.1.2 genel toplamı = Σ81 il (+ atanmamış), kaza ve ölüm için. | KOD | 10 yılın hepsinde eşit (ör. 2016 ölüm 1.405, 2023 ölüm 1.966). |
| P1 | H-10 | Panel commit'ten sonra yeniden üretilir; rapordaki git alanı temiz commit gösterir. | KOD | `git:` alanında `+değişiklik` yok; SHA rapora işlenir. |
| P1 | H-11 (N03, R-04, N13) | SGK'ya bilgi edinme başvurusu: (a) 2023 il × ay iş kazası ölümü; (b) il × NACE (2 hane) kaza ve ölüm, 2017–2025; (c) iş kazasında il atama kuralı; (d) payın stajyer/çırak içerip içermediği; (e) 2018 şiddet kırılımı. | KULLANICI | Başvuru numarası ve tarihi DURUM.md'de; yanıt gelince sapma kuralına göre ek. |
| P1 | H-12 (başlık) | Proje başlığı ve plan §1–2, §6 Bölüm 5'teki karara göre güncellenir. AS1 "il toplam ölüm, kompozisyon ayrıştırmalı" olarak yeniden yazılır. | KULLANICI | Plan ve README'de yeni başlık; AS1–AS5 güncel. |
| P2 | H-13 (N01, N17) | Birincil model + RI (≥ 10.000 çekiliş, tohum sabit) + il kümeli SE + Conley–Taber. Ön dönem 2017–2022. | YÖNTEM | θ_T yeniden üretilebilir (bu raporda 11 il: 0,150; 10 il: 0,182, tolerans ±0,005); RI p raporlanır. |
| P2 | H-14 (N02) | θ_W: E_std ile; RR duyarlılığı (2,5 / 3,2 / 4,0 / ön dönem ortalaması); en az 5 sektörlü sürüm. | YÖNTEM | θ_W ve θ_T yan yana tabloda; RR'ye duyarlılık grafiği. |
| P2 | H-15 (R-02, N05, N06) | Payda sağlamlıkları: aktif 4/1-a (2019–25), nüfus, offset yerine kontrol, 2022'de sabitlenmiş payda; mümkünse aylık ortalama. EYT maruziyeti vekili: il bazında 2022→23 yaşlılık aylığı artışı (B2'de il kırılımı varsa) × sonrası. | YÖNTEM (+ KOD: B2 il tablosu) | Tablo: payda × θ_T; işaret ve büyüklük değişimi yorumlanır. |
| P2 | H-16 (N09) | Havuzlanmış SDID (OHAL-10 agregası; Donör-60, yani komşular ve Elazığ hariç). İl bazlı SCM yalnız betimsel. | YÖNTEM | SDID tahmini ve plasebo SE; Poisson ES ile yön tutarlılığı tablosu. |
| P2 | H-17 (R-04) | 2023 akut faz katsayısı; 75 ve 87 ölüm düşülmüş sınır serileri. | YÖNTEM | Üç 2023 tahmini yan yana; ana etki (2024–25) değişmez. |
| P2 | H-18 (N11, N12, N19) | Donör sağlamlıkları: komşular dahil (4 kura ili hariç), göçte ilk 10 hariç, Bartın hariç (ölüm), İstanbul hariç, sigortalı ≥ 50 bin; leave-one-out. | YÖNTEM | Sağlamlık tablosu; önceden kayıtlı yön ölçütü. |
| P3 | H-19 (K25) | ESAW eşlemesi: SGK "4 gün" sütununun kaza gününü içerip içermediği metaveriden ya da SGK'dan teyit edilir; gerekiyorsa `kaza_g4p` eklenir. | KULLANICI → KOD | Sözlükte kaynaklı tanım. |
| P3 | H-20 (K08, K15, K20, K24) | Ek-9 2016 notu, `requirements.lock`, 4/1-a başlık kalıbı, Excel için utf-8-sig kopya. | KOD | Testler geçer; sözlük notları var. |
| P3 | H-21 (R-09) | 2016/2017 ölüm tanımı: 2016–2017 metaveri ve dipnot karşılaştırması; gerekirse SGK teyidi. 2016 yalnız sağlamlık analizinde kaldığı için öncelik düşük. | KOD/KULLANICI | Sözlükte not. |

---

## 5. Kullanıcıya sorulacak kararlar

**1. Ana tedavi grubu ve `ohal` değişkeni**
- (a) Resmî OHAL-10 ana grup. Elazığ tedavi ve donör havuzunun dışında, `deprem11` sağlamlık analizi.
- (b) 11 il (SBB tanımı) ana grup, değişken adı `deprem11`.
- (c) Mevcut hâl: 11 il, adı `ohal`.
- **Önerim: (a).** Politika tanımı 10 il (CK 6785), Elazığ'ın ön dönemi 2020 depremiyle kirli. Sonuç seçime duyarlı değil (0,182 / 0,150).

**2. Birincil sonuç ve tahmin hedefi**
- (a) `olum`, toplam etki θ_T birincil; sektör içi θ_W anahtar ikincil.
- (b) `kaza_g5p` birincil.
- (c) `kaza` birincil (plandaki AS1'e en yakın).
- **Önerim: (a).** Ön dönem paralelliği yalnız ölümde var. Kaza serileri hem eğilimli hem payda-kapsam uyumsuzluğundan etkileniyor. Bugünkü veride θ_T ≈ +0,15–0,18 (RI p ≈ 0,02–0,03), θ_W ≈ 0. Bulgu büyük olasılıkla "kompozisyon" olarak raporlanacak. Bunun baştan kabul edilmesi gerekir.

**3. Yöntem ve başlık**
- (a) Başlığı *"…İş Kazası Ölümlerine Etkisi: Sentetik Fark-içinde-Farklar ve Poisson Olay Çalışması"* yap. Birincil çıkarım Poisson ES + RI, eş tahminci havuzlanmış SDID.
- (b) "Sentetik Kontrol" başlıkta kalsın, SDID birincil, Poisson ES ikincil.
- (c) Başlık ve plan aynı kalsın (il bazlı SCM birincil).
- **Önerim: (a).** (b) kabul edilebilir bir ikinci tercih. (c) savunulamaz (N09/N10, doğrulama #8).
- GitHub depo adını değiştirmek dışa dönük bir iş; karar senin. Depo adı kalsa bile README ve plan yeni başlığı kullanmalı.

**4. SGK'ya bilgi edinme başvurusu**
- (a) Şimdi başvur: il × ay ölüm 2023, il × NACE kaza/ölüm, il atama kuralı, payın kapsamı.
- (b) Başvurma, mevcut veriyle bitir.
- **Önerim: (a).** Yanıt yaklaşık 15 iş günü sürer. Yanıt gelirse "inşaat sektöründe" iddiası doğrudan ölçülebilir ve 2023 deprem anı ölümleri ayrılabilir. Gelmezse plan (a)'daki gibi sürer; ön-kayda sapma kuralı yazılır.

---

## 6. Önerilen ana spesifikasyon

Birincil analiz, 2017–2025 il × yıl panelinde **resmî OHAL-10** ilinin 2024–2025 iş kazası ölüm sayısını, il ve yıl sabit etkili bir **Poisson olay çalışmasıyla** (offset = log zorunlu sigortalı, B1 2025 Tablo 1.10 serisi) tahmin eder. Karşılaştırma grubu, birinci halka komşuları, Elazığ'ı ve kura konutu alan 4 ili dışlayan donör havuzudur. 2023 ayrı bir akut faz katsayısı alır. Çıkarım, donörler arasında rastgele 10'lu atamalarla randomizasyon testine dayanır. Kompozisyona göre standardize edilmiş ikinci tahmin (θ_W), toplam etkinin (θ_T) ne kadarının sektör içi riskten geldiğini ayırır. Havuzlanmış SDID eş tahminci olarak yön tutarlılığını sınar.

- **Birincil sonuç:** `olum`.
- **İkincil (Holm):** `kaza_g5p` (2018 hariç), `kaza` (bildirim tanısı; eğilimli ve eğilimsiz), `olum_kaza_1000`, offset'siz ölüm sayısı.
- **Tedavi:** `ohal` = CK 6785, 10 il; D2023 ve D2024–25 ayrı. Birincil parametre θ_T = β(2024–25), ölçek e^θ − 1.
- **Heterojenlik (önceden kayıtlı):** Ağır-4 (Hatay, K.Maraş, Adıyaman, Malatya) / Orta / Hafif katmanları. Sürekli doz (`kura_konut_1000`) yalnız keşifsel; doz ile kompozisyon eş-doğrusal (ρ_s = 0,84–0,93).
- **Donör havuzu:** 70 − 10 birinci halka komşu = 60. Elazığ zaten tedavi dışı bırakıldığı için donöre alınmaz. Kura konutu alan 4 il (Sivas, Kayseri, Bingöl, Tunceli) komşu listesinde.
- **Ön dönem:** 2017–2022 (6 yıl); `kaza_g5p` için 2018 hariç. 2016 yalnız sağlamlık analizinde (düzeltilmiş payda ile).
- **Payda:** zorunlu sigortalı (Tablo 1.10). Sağlamlık: aktif 4/1-a (Tablo 1.7; 2019–25), nüfus, offset yerine kontrol, sabit 2022 paydası.
- **Tahmin hedefleri:** θ_T (birincil, kompozisyon dahil); θ_W (offset E_std; ulusal sektör-yıl hızları, en az inşaat/diğer, tercihen 5 grup; RR duyarlılığı); θ_T − θ_W betimsel.
- **Çıkarım:** RI ≥ 10.000 çekiliş (tohum 20230206), iki yönlü. Destekleyici: il kümeli SE (aşağı yanlı olduğu belirtilir), Conley–Taber. İl bazında yalnız betimsel ve küçültülmüş (shrinkage) tahminler.
- **Güç:** plasebo sd ≈ 0,060–0,065, yani MDE ≈ 0,17–0,18 log (%19–20). Ağır-4 için yaklaşık iki katı. Anlamsız sonuç güven aralığıyla raporlanır.
- **Önceden kayıtlı sağlamlıklar (ilk 6):** RR duyarlılığı; 2023'te 75/87 ölüm düşülmüş seriler; payda alternatifleri; `deprem11`; Elazığ ve Malatya hariç; 2025 hariç (NACE Rev.2.1).
- **Bilinen sınır:** il × sektör kaza verisi olmadan "inşaat sektöründe kaza" doğrudan ölçülemez. İnşaat kanalı yalnız θ_T − θ_W ayrıştırmasıyla dolaylı ölçülür.
