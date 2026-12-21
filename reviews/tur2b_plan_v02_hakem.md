# Denetim tur 2b: Ön-analiz planı TASLAK v0.2, dondurma öncesi kısa hakem kontrolü

**Denetleyen:** bağımsız hakem (nedensel çıkarım, randomizasyon çıkarımı, Poisson panel modelleri, tekrarlanabilirlik)
**Tarih:** 2026-12-21
**Denetlenen:** `docs/on_analiz_plani.md` (TASLAK v0.2). Karşılaştırılanlar: `reviews/tur2_on_analiz_plani.md` (P2-01…P2-14), `reviews/tur2_veri_hatti.md` (A-01…A-10).
**Kod ve çıktılar:** `src/deprem_isg/tahmin.py`, `src/deprem_isg/sektor.py`, `scripts/{plasebo_guc,tani_tablo17,zamanda_plasebo,build_sektor}.py`, `tests/test_tahmin.py`, `tests/test_sektor.py`, `reports/{guc_mde,tani_tablo17,zamanda_plasebo,sektor_kalite}.md`, `data/interim/plasebo/*.npy`.

**Kör kural uygulandı.** Deprem-11'in 2023 ve sonrasına ait hiçbir etki tahmini (A, B, C ya da ham fark) hesaplanmadı. Deprem-11 verisi yalnız `yil <= 2022` süzgeciyle (betikte `assert`) ön dönem tanılarında kullanıldı. Plasebo hesapları yalnız Donör-60 içinde yapıldı. Tablo 1.7'nin 2023–2025 sayfaları yalnız ayrıştırıcının çalışıp çalışmadığını görmek için okundu, değer yazdırılmadı. Betikler depo dışında geçici bir klasörde (`<geçici-klasör>/v1_npy.py`, `v2_tani.py`, `v3_bagimsiz.py`, `k.py`). Depoda bu rapor dışında hiçbir dosya değiştirilmedi.

**Testler:** `pytest tests/test_tahmin.py tests/test_sektor.py`: **26 passed** (115 s).

---

## 1. Hüküm: **KOŞULLU**

Tur 2'nin P0 bulgularının neredeyse tamamı plana doğru işlenmiş. Kod plan metniyle tutarlı. Rapor sayıları kayıtlı plasebo dağılımlarından birebir yeniden üretildi. Kod hatası olarak yalnız p ile aralık arasında dar bir tutarsızlık var (H2b-03).

Plan dondurulmadan önce iki P0 metin düzeltmesi ve bir usul adımı gerekiyor. Hiçbiri yeni veri ya da etki tahmini istemiyor:

1. **H2b-01 (P0).** §7'deki b(M) = 4,5·M sınırı "tutucu" değil. Ön dönemin tam doğrusal olduğu varsayımına dayanıyor ve bu varsayım Δ^SD'nin kendi mantığıyla çelişiyor. B'nin doğru en kötü durum katsayısı ≈ **11,3·M**, planınkinin 2,5 katı.
2. **H2b-02 (P0).** Holm ailesinde `kaza` ve θ_W için A'nın p'si kullanılıyor. Oysa bu iki sonucun ön dönem eğilimi donör dağılımının %100 ve %99,6 yüzdeliğinde. θ_W'nin yüzdeliği bu turda hesaplandı. Ön kayda paralel eğilim varsayımının çöktüğü bilinen bir doğrulayıcı test girmiş oluyor. Dondurmadan önce karar verilip yazılmalı.
3. **Usul (H2b-10, P1).** `tahmin.py`, `sektor.py`, dört betik, iki test dosyası ve dört rapor git'te izlenmiyor. `plan-v1` etiketi bunlar commit edilmeden atılırsa dondurulan plan, var olmayan bir kod durumuna atıf yapar.

Bu üç madde işlendikten sonra plan dondurulabilir. Diğer bulgular P1/P2'dir.

---

## 2. Bulgu kapanış tablosu

| Bulgu | Önem (tur 2) | Plan bölümü (v0.2) | Durum | Not |
|---|---|---|---|---|
| P2-01 §0 beyanı | P0 | §0 | **KAPANDI** | +0,183 / −0,052 ve `olum` sayıları beyan edilmiş. Küçük ifade sorunu: H2b-11(a). |
| P2-02 Değiştirilebilirlik | P0 | §5 (uyarı, koşullu RI), §11.1, §13 | **KISMEN** | Uyarı ve etiket var. Koşullu RI'nın uygulama kuralı eksik (H2b-04). Ana ön dönemdeki (2017–2022) yüzdelik (%99,9; bu turda yeniden üretildi) planda yok, yalnız 2019–2022 değeri (%99,2) var. |
| P2-03 Karar kuralı | P0 | §4.2, §6 | **KAPANDI** | Kullanıcı kararıyla kural A ∧ B, dört durum kapsayıcı. Boyut 0,0013 ve MDE 0,114 doğrulandı. "Aralık 0'ı dışlıyor" ile "p ≤ 0,05" arasında dar bir pencere var (H2b-03). |
| P2-04 RI prosedürü | P0 | §5, §9 | **KAPANDI** | Deprem-11 dışarıda, asimetrik p, kapalı biçimli aralık, 10.000 çekiliş, Ağır-4 tam sayım. Kodla aynı. |
| P2-05 A/B kesin tanımı | P0 | §4.1 | **KAPANDI** | İmputasyon, A tabanı 2022, B eğilimi yalnız ön dönemden. statsmodels ile bağımsız uygulama 3 çekilişte 1e-6 düzeyinde aynı. |
| P2-06 SDID | P0 | §4.3 | **KAPANDI** | Agrega seri, 2023 dışarıda, ζ = (11·2)^{1/4}·σ̂, ζ_λ, sınırlılıklar. "λ_2022 ort. 0,97" doğrulandı (300 çekilişte 0,967). |
| P2-07 Holm ailesi | P0 | §8 | **KAPANDI (biçimsel)** | Hipotez başına tek p, `olum`'da C yok, `gig_gun` betimsel. **İçerik sorunu yeni bulgu H2b-02 (P0).** `kaza` için 2018'in dahil olup olmadığı yazılmamış (H2b-05). |
| P2-08 MDE | P0 | §6 | **KAPANDI** | Tanım ve bütün sayılar `.npy`'den birebir yeniden üretildi (§4). |
| P2-09 θ_W verisi | P0 | §1, §2, §3 | **KAPANDI** | Veri çıkarılmış, 36/36 kontrol geçmiş, SHA'lar doğrulandı. Beş sektör grubu, Rev notu ve 2016 dışlaması yazılı. |
| A-01 θ_W ayrıştırma | P1 | §2, `sektor.py` | **KAPANDI** | Gruplar, Rev.2.1 eşlemesi ve 41.10→68.12 notu planda. Σ E_std = ulusal sayı testi var. |
| A-02 Tablo 1.7 | P1 | §10.3, §11.1, §13 | **KAPANDI** | 2019–2022 tanısı yapılmış. Bu turda 2023, 2024 ve 2025 Tablo 1.7 de `parse_tablo17` ile ayrıştırıldı: her yıl 81 il, 3/3 kontrol geçti. Sağlamlık 3 uygulanabilir. |
| A-03 2018 dışlaması | P1 | §3, test `test_2018_ve_2016_varsayilan_orneklemde_yok` | **KAPANDI (varsayılan yol)** | Varsayılan yıl kümesi 2018 ve 2016'yı dışlıyor, test geçiyor. Açıkça `yillar` verildiğinde koruma yok (H2b-08, P2). |
| A-04 NACE bayrağı ve §8.4 gerekçesi | P1 | §10.4 | **KISMEN** | Plan §10.4 hâlâ "2025 hariç (NACE Rev.2.1 geçişi)" diyor. V2-20'ye göre bu gerekçe `kaza_g5p` / `sigortali` için geçersiz (H2b-06). `panel.py` satır 169'da `nace_rev_b1` hâlâ `np.where(yil>=2025, …)` ile sabit kodlu, ama kod kısmı tur 2'de "Faz 2 başı" olarak zamanlanmıştı, dondurmaya engel değil. |
| P2-10 Rambachan–Roth | P1 | §7 | **KISMEN → H2b-01 (P0)** | Δ^SD birincil seçilmiş, ama sınır formülü tutucu değil. |
| P2-11 EYT, stajyer/çırak | P1 | §10.3, §10 son madde, §11.1, §13 | KAPANDI | |
| P2-12 Ağırlıklandırma | P1 | §2 | KAPANDI | |
| P2-13 Sabitlenmemiş kararlar | P1 | §5, §9, §10, §14 | KAPANDI | Küçültme kaldırılmış, `requirements.lock` var. |
| P2-14 Zamanda plasebo | P2 | §11.2 | KAPANDI | Deprem-11 sahte θ (A +0,0521, B −0,0225) statsmodels ile bağımsız aynı. A RI p 0,3672 ve aralık [−0,048; 0,135] 10.000 çekilişle yeniden üretildi. |

---

## 3. Plan ve kod tutarlılığı (görev 2)

| Konu | Plan | Kod | Sonuç |
|---|---|---|---|
| A, taban 2022 | §4.1: il FE + yıl FE + D·1[t=k], k ∈ {2017, 2019, 2020, 2021} | `imputasyon`, `on_kukla = [k < ref]` yalnız tedavi görmemiş gözlemlerde (satır 192, 202–203) | Tutarlı. Bağımsız statsmodels uygulamasıyla aynı (çekiliş 0, 5, 123: fark < 1e-6). Tedavi illerinin il FE'si, ön dönem kuklaları nedeniyle grup düzeyinde 2022'ye bağlanıyor. "Taban 2022" ifadesi agrega için doğru. |
| B, eğilim | D·(t − 2022), yalnız ön dönem | satır 200–201; sonra dönem gözlemleri modele girmiyor | Tutarlı. Kayma testi geçiyor (fark < 1e-10). |
| A0 | §10.8 sağlamlık | satır 204 | Tutarlı |
| RI p | §5 formülü | `ri_p` satır 342–349 | Birebir aynı |
| Kapalı aralık | [θ̂ − q_{0,975}, θ̂ − q_{0,025}] | `ri_aralik_kayma`, `np.quantile` (doğrusal ara değer) | Plan metniyle aynı, ama p ile tutarsız bir pencere var (**H2b-03**). |
| MDE | MDE⁺ = q_{0,975} − q_{0,20}, MDE⁻ = q_{0,80} − q_{0,025} | `mde` satır 395–397 | Tutarlı. Sabit kayma altında türetim doğru. |
| SDID agrega ζ | (11·2)^{1/4}·σ̂. σ̂ donörlerin ardışık ön dönem farklarından, 2017→2019 bir kez | `sdid_agrega` → `n_tedavi_zeta` = 11; `gurultu` yalnız kontrol satırlarından, `np.diff` sütunlar boyunca | Tutarlı. FW adımı, seyreltme (max/4) ve durdurma ölçütü, R `synthdid`'in `fw.step` / `sc.weight.fw` / `sparsify` işlevleriyle adım adım aynı görünüyor. Bu karşılaştırma **genel bilgiye** dayanıyor; R kaynağı bu turda açılmadı. |
| 2018 / 2016 dışlama | §3 | `ON_YILLAR` varsayılanı; test | Varsayılan yolda tutarlı. Açık `yillar` verilince koruma yok (H2b-08). |
| E_std | §2: Σ_s S_its·λ_st, beş grup | `sektor.beklenen_std`. `grup_of`: 05–09, 10–33, 41–43, 49–53, diğer. λ'nın paydası = Σ il Tablo 1.11 | Tutarlı. Σ_i E_std = ulusal bölüme atanmış sayı testi geçiyor. 2018 E_kaza_g5p_std bozuk, ama 2018 zaten dışarıda. |

**Kod hatası:** yalnız H2b-03, somut örnek aşağıda. Başka hata bulunmadı.

---

## 4. Rapor sayılarının bağımsız yeniden hesabı (görev 3)

`data/interim/plasebo/cekilisler.npy`, `tahmin.plasebo_cekilisleri(Donör-60, 11, 10000, tohum 20230206)` ile birebir aynı (10.000 benzersiz grup).

Kayıtlı `.npy` değerleri, güncel kodla 8 çekilişte (0–4, 777, 4242, 9999) A, B, C ve A0 için **0 farkla** yeniden üretildi. Bu önemli bir kontrol, çünkü `B_imp.npy` (18:03) ve `A0_imp.npy` (18:02) `tahmin.py`'nin son değişikliğinden (18:53) önce yazılmış. Ayrıca statsmodels ile kurulan bağımsız imputasyon (3 çekiliş) A ve B'yi 1e-6 içinde verdi.

| Sayı | Plan §6 / rapor | Yeniden hesap |
|---|---|---|
| A: SD / MDE⁺ / MDE⁻ | 0,032 / 0,092 / 0,086 | 0,0319 / 0,0922 / 0,0860 |
| B: SD / MDE⁺ / MDE⁻ | 0,041 / 0,106 / 0,122 | 0,0412 / 0,1060 / 0,1225 |
| C: SD / MDE⁺ / MDE⁻ | 0,030 / 0,083 / 0,084 | 0,0300 / 0,0825 / 0,0843 |
| A ∧ B boyutu | 0,0013 | 0,0013. Aynı değer çekiliş başına "kalan 9.999'a göre §5 p'si" kuralıyla da çıkıyor. |
| A ∧ B MDE⁺ | 0,114 | 0,114 (0,001 ızgara) |
| A ∧ B gücü, τ = 0,05 / 0,08 / 0,10 / 0,12 / 0,15 | 16 / 49 / 68 / 84 / 96 | 15,8 / 48,9 / 68,2 / 84,5 / 96,5 |
| corr(A, B), corr(A, C) | 0,28 / 0,89 | 0,278 / 0,891 |
| "Havuz ile imputasyon özdeş (corr 1,00)" | §6 | corr 1,00, ama en büyük mutlak fark A 0,0030, B 0,0028. "Özdeş" fazla güçlü bir ifade (H2b-11b). |
| Tablo 1.7 tanısı | §11.1 | Plandaki değerler `reports/tani_tablo17.md` ile aynı. Ana ön dönemde (2017–2022) `kaza_g5p` eğilimi 0,0536, %99,9 (2.000 çekiliş). |
| Zamanda plasebo A | +0,052, %81,7, p 0,37, [−0,048; 0,135] | +0,0521, %81,6, p 0,3672, [−0,048; 0,135] (10.000) |
| Zamanda plasebo B | −0,022 | −0,0225 (bağımsız) |
| SDID λ_2022 | ort. 0,97 | 0,967 (300 çekiliş; medyan 1,000) |
| Veri SHA'ları | §3 | panel `d6325c2c…`, `fa5bc1bc…`, `8311fd4f…`, `d9677379…`: dördü de tutuyor (LF) |

Sonuç: §6 ve §11'deki sayılar doğru aktarılmış.

---

## 5. §7 Δ^SD sınırı (görev 4)

**Planın türetimi, kendi varsayımı altında doğru.** e_h, 2022'den h yıl sonraki sapma olsun. e_0 = e_{−1} = 0 (ön dönem tam doğrusal) ve |Δ²e| ≤ M ise e_h ≤ M·h(h+1)/2. Buradan 2024 için 3M, 2025 için 6M, ortalaması 4,5M çıkar.

**Ama bu varsayım Δ^SD ile tutarsız ve sınır tutucu değil.** B, ön dönemdeki 5 noktadan (2017, 2019–2022) en küçük kareler doğrusu kurup ileri uzatıyor. δ'nın ikinci farkları ön dönemde de en çok M ise (Δ^SD'nin tanımı bu; 2018 ve 2023 de yol üzerinde), B'nin yanlılığı ikinci farkların doğrusal bir birleşimidir: Σ_j w_j·Δ²δ_j. Ağırlıklar (eşit yıl ağırlıklı EKK, Δ² t = 2018…2024 noktalarında):

| Δ² noktası | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|
| w_j | 0,69 | 1,38 | 2,12 | 2,60 | 2,50 | 1,50 | 0,50 |

- Bütün ağırlıklar pozitif. En kötü durum, sabit eğrilikli (ikinci dereceden) bir yoldur, ve sınır **b(M) = Σ w_j · M = 11,29·M**.
- Plan yalnız son üç terimi (2,5 + 1,5 + 0,5 = 4,5) sayıyor.
- Poisson ağırlıklarıyla, donör plasebo gruplarında B'nin sayısal türevinden: κ = 10,91 / 10,78 / 10,99 (çekiliş 0, 1, 2). EKK değeri 11,3 bunların üstünde, yani tutucu.

Ön dönemde M = 0,01 düzeyindeki bir eğrilik veriyle dışlanamaz. Deprem-11'in gözlenen ön dönem ikinci farkları: t = 2020'de −0,084, t = 2021'de +0,082. Donör plasebolarında aynı ikinci farkların SD'si 0,072 ve 0,051. Deprem-11'in |Δ²|'si 2021'de plasebonun %90,8 yüzdeliğinde, yani gürültüyle uyumlu. Dolayısıyla "ön dönem doğrusal kabul edilir" bir kısıt değil, ek bir varsayımdır.

**Rambachan–Roth ile ilişki.** Gerçek RR Δ^SD tanımlanan kümesi, ön dönem katsayılarını veri olarak alır. Merkezi, ön dönemin **son iki noktasından** dışdeğerlemedir, EKK doğrusu değildir. Deprem-11'in ön dönem katsayıları (yalnız ≤ 2022, A, taban 2022) şunlar: −0,274 / −0,185 / −0,095 / −0,089 / 0. Bunlarla son iki noktadan dışdeğerleme ile EKK dışdeğerlemesinin farkı (h = 2, 3 ortalaması) d = 0,221 − 0,122 = **0,099**. Gürültüsüz RR kümesi bu yüzden B ± 4,5M'ye değil, (B − 0,099) ± 4,5M'ye karşılık gelir. Gürültülü β ile RR'nin FLCI ya da koşullu prosedürü (genel bilgi) bu ikisi arasında bir ağırlıklandırma yapar. Bu nedenle planın sürümü "RR'nin tutucu uyarlaması" olarak adlandırılamaz.

Önerilen düzeltme H2b-01'de. Sabit kestirici (B) için en kötü durum sınırı κ·M'dir. Bu sınır, ön dönem hakkında ek varsayım gerektirmeden Δ^SD(M) altında geçerlidir.

---

## 6. §4.2 karar tablosu ve kalan araştırmacı serbestlikleri (görev 5)

- **Kapsayıcılık.** {aynı işaret, farklı işaret} × {ikisi, biri, hiçbiri 0'ı dışlıyor} durumlarının hepsi dört satıra düşüyor. Farklı işaret ama ikisi de anlamlı durumu (4)'e giriyor. İşaret nokta tahmininden tanımlı, çelişki yok. θ̂ = 0 sıfır olasılıklı.
- **Çelişki kaynağı.** "Aralık 0'ı dışlıyor" ile "%5 RI testi" kodda iki farklı kuralla hesaplanıyor (H2b-03). Hangisinin belirleyici olduğu yazılmalı.
- **Sabitlenmemiş serbestlikler:**
  - (a) Koşullu RI'nın uygulama kuralı (H2b-04).
  - (b) `kaza` ikincilinde 2018'in dahil olup olmadığı (H2b-05).
  - (c) Sağlamlık analizlerinde plasebo havuzu ve çekilmiş il sayısı: OHAL-10'da 10'lu, leave-one-out'ta 10'lu, "komşular dahil"de 70'lik havuz (H2b-05).
  - (d) Orta-4 ve Hafif-3 için RI tam sayım mı, örnekleme mi: C(60,4) = 487.635 ve C(60,3) = 34.220 (H2b-05).
  - (e) Özette hangi sayının "θ_T tahmini" olarak verileceği (H2b-09).
  - (f) M*'ın yalnız durum (4)'te mi, her durumda mı raporlanacağı (H2b-09).
  - (g) Holm p'sinin kestiricisi (H2b-02).

---

## 7. Yeni bulgular

### H2b-01 · P0 · §7 Δ^SD sınırı tutucu değil: b(M) = 4,5·M yerine ≈ 11,3·M

**Kanıt.** §5'teki ağırlık tablosu ve Poisson sayısal türevleri. b(M) = 4,5·M yalnız "ön dönem tam doğrusal" ek varsayımı altında geçerli. Δ^SD(M) altında sabit kestirici B'nin en kötü durum yanlılığı 11,29·M (EKK) ya da 10,8–11,0·M (Poisson, donör plaseboları). M = 0,02'de plan ±0,09 genişletiyor; doğru sınır ±0,23. Plandaki "basitleştirilmiş ve tutucu bir uyarlama" ifadesi yanlış.

**Önerilen plan metni (§7 birinci madde yerine):**
> "**Birincil: sabit kestirici B için Δ^SD en kötü durum sınırı.** Deprem-11'in göreli eğilim yolu δ_t'nin ikinci farklarının 2017–2025 arasındaki bütün takvim yıllarında (gözlenmeyen 2018 ve dışarıda bırakılan 2023 dahil) |Δ²δ_t| ≤ M (log/yıl²) olduğu varsayılır. Ön dönemin doğrusal olduğu ayrıca varsayılmaz. B, ön dönemde (2017, 2019–2022) kurulan doğrusal eğilimin dışdeğerlemesi olduğundan yanlılığı Σ_j w_j·Δ²δ_j biçimindedir. Eşit yıl ağırlıklı en küçük kareler yaklaşımında w = (0,69; 1,38; 2,12; 2,60; 2,50; 1,50; 0,50) (Δ² noktaları 2018…2024) ve hepsi pozitiftir. Bu yüzden b(M) = 11,3·M. Poisson ağırlıklarıyla bu katsayı donör plasebolarında 10,8–11,0'dır, 11,3 tutucudur. B'nin RI aralığı her iki yönde b(M) kadar genişletilir. M ∈ {0; 0,005; 0,01; 0,02} raporlanır. Bozulma değeri M* = (B aralığının 0'a yakın ucunun mutlak değeri) / 11,3, B'nin aralığı 0'ı dışlamıyorsa M* = 0. Karşılaştırma ölçeği olarak donör plasebolarında ön dönem ikinci farklarının SD'si (≈ 0,05–0,07) verilir. Ek varsayımlı dar sürüm: ön dönem tam doğrusal kabul edilirse sınır 4,5·M olur. Bu sürüm yalnız 'ön dönem doğrusallığı varsayımıyla' etiketiyle verilir. Bu yöntem Rambachan–Roth (2023) Δ^SD kısıtının sabit bir kestiriciye uygulanmış en kötü durum sürümüdür. HonestDiD'in koşullu ya da FLCI prosedürü değildir ve tanımlanan kümenin merkezini ön dönem katsayılarından yeniden kurmaz."

### H2b-02 · P0 · Holm ailesinde `kaza` ve θ_W için A'nın p'si, paralel eğilim varsayımı bilinerek çökmüşken

**Kanıt (yalnız 2017–2022 verisi, 2.000 donör çekilişi, B modelinin eğilim katsayısı):**

| Sonuç / offset | Deprem-11 ön dönem eğilimi | Plasebo ort. (SD) | Yüzdelik |
|---|---|---|---|
| `kaza_g5p` / log sigortalı | 0,0536 | 0,0026 (0,0169) | 99,9 |
| `kaza_g5p` / log E_std (θ_W) | **0,0468** | 0,0024 (0,0162) | **99,6** |
| `kaza` / log sigortalı | 0,0573 | 0,0041 (0,0171) | 100,0 |
| `olum` / log sigortalı (2018 dahil) | 0,0065 | 0,0043 (0,0302) | 50,3 |

- θ_W'nin ön dönem tanısı planda yok. Eğilim sürerse A'nın θ_W'deki yanlılığı ≈ 0,047 × 2,5 ≈ 0,12 log olur, MDE'nin üstünde.
- §8 bu iki hipotez için Holm p'sini A'dan alıyor. Böylece Holm kararı büyük olasılıkla ön dönem eğilimini ölçmüş olur.
- `olum` için A uygun.
- Bu, birincil karar kuralına ilişkin kullanıcı kararlarını etkilemez. Yalnız ikincil ailenin p kaynağı değişir.

**Önerilen plan metni (§8):**
> "Her hipotez için Holm p'si, ön dönem eğilim tanısına (§11) göre önceden seçilen tek kestiricinin RI p-değeridir: (1) `olum`: A (ön dönem eğilimi %50 yüzdelik). (2) `kaza`: **B** (%100 yüzdelik); A da raporlanır, Holm'a girmez. (3) `gig_gun`: A, betimsel. (4) θ_W: **B** (log E_std offsetiyle Deprem-11 ön dönem eğilimi 0,047/yıl, donör plasebolarında %99,6 yüzdelik; tur 2b); A da raporlanır. B'nin plasebo dağılımları ve MDE'leri bu sonuçlar için dondurmadan önce hesaplanıp §6'ya eklenir."

§11'e θ_W satırı eklenmeli. Alternatif: A kalır, ama `kaza` ve θ_W Holm'dan çıkarılıp betimsel olarak verilir ve m = 2 olur. İki yoldan biri dondurmadan önce yazılmalı.

### H2b-03 · P1 · Kod: `ri_aralik_kayma` ile `ri_p` aynı testi ters çevirmiyor

**Kanıt (somut girdi, kayıtlı `A_imp.npy`):**
- Plasebo sıralı değerleri (0 tabanlı): s[9749] = 0,0656132, s[9750] = 0,0657043. `np.quantile(·, 0,975)` = 0,0656154.
- θ̂ = 0,065660 için `ri_p` = **0,0502**: 10.000 plasebodan 250'si θ̂'dan büyük ya da eşit, 2·251/10.001 > 0,05, test reddetmez.
- Aynı θ̂ için `ri_aralik_kayma` = (**0,000044**; 0,1214): aralık 0'ı dışlıyor.
- Sonuç: §4.2'deki "aralık 0'ı dışlıyor" ile "%5 RI testi" farklı karar veriyor. Pencere dar (A için ≈ 9·10⁻⁵ log), ama ön kayıtta tanımsız bırakılmamalı.

**Neden.** p, (1 + sayım)/(R + 1) kuralını kullanıyor. Aralık ise `np.quantile`'ın doğrusal ara değerini kullanıyor. p ≤ α ⇔ #{θ_p ≥ θ̂} ≤ m ile m = ⌊α(R+1)/2⌋ − 1 (R = 10.000 için 249), bu da θ̂ > s_(R−m) demek (1 tabanlı sıra istatistiği; burada s_(9751)).

**Önerilen düzeltme.**
- Kod: `ri_aralik_kayma` p'nin tersini sıra istatistikleriyle versin: `m = floor(alfa*(R+1)/2) - 1; s = sort(p); return theta - s[R-m-1], theta - s[m]` (0 tabanlı). Bir test `ri_p(theta - lo) > alfa` ve `ri_p(theta - lo + ε) ≤ alfa` olmalı.
- Plan §5'e ekle: "Karar tablosunda '0'ı dışlıyor', §5'teki p ≤ 0,05 demektir. Raporlanan aralık bu testin ters çevrilmesidir (sıra istatistikleriyle). Uyuşmazlık olursa p belirleyicidir."

### H2b-04 · P1 · Koşullu RI uygulanabilir, ama kuralı eksik

**Kanıt.** Deprem-11'in ön dönem (2017, 2019–2022) `kaza_g5p` toplamı donör gruplarının %14,7 yüzdeliğinde. Kayıtlı 10.000 çekilişten **2.963**'ü ±%50 koşulunu sağlıyor. Planda şunlar yazılı değil: hangi yılların toplanacağı, alt küme mi yeni çekiliş mi kullanılacağı, R ve hangi kestiricilere uygulanacağı.

**Önerilen plan metni:**
> "Koşullu RI: T₁₁ = Deprem-11'in 2017 ve 2019–2022 `kaza_g5p` toplamı. Birincil 10.000 çekilişten ön dönem toplamı [0,5·T₁₁; 1,5·T₁₁] aralığında olanlar alınır (dondurma öncesi sayım 2.963). p ve aralık aynı formüllerle bu alt kümeden hesaplanır. A ve B için raporlanır, karar tablosunu değiştirmez."

### H2b-05 · P1 · İkincil sonuçlar ve sağlamlık analizleri için yıl kümesi ve plasebo kuralı

- `kaza` için 2018 dahil mi? Kırılma 5+ payında. Toplam `kaza` 2018'de süreksiz görünmüyor: ulusal 430.985, 2019'da 422.463. Kodun varsayılanı 2018'i dışlıyor.
- Sağlamlık analizlerinde plasebo havuzu ve çekilmiş il sayısı yazılı değil: OHAL-10'da 10 il; leave-one-out'ta 10 il; "komşular dahil"de 70'lik havuz; "İstanbul hariç"te 59.
- Orta-4 ve Hafif-3 RI'sının tam sayım mı olacağı yazılı değil.

**Önerilen plan metni:**
> "`kaza`: 2018 hariç (varsayılan yıl kümesi; `kaza_g5p` ile aynı örneklem). Her sağlamlık analizinde RI aynı kuralla yeniden kurulur: havuz = o analizin donör havuzu, çekilmiş il sayısı = o analizin tedavi il sayısı, 10.000 çekiliş, tohum 20230206. Atama sayısı ≤ 500.000 ise tam sayım yapılır (Ağır-4, Orta-4: C(60,4); Hafif-3: C(60,3))."

### H2b-06 · P1 · A-04: §10.4 gerekçesi düzeltilmemiş

§10.4 "2025 hariç (NACE Rev.2.1 geçişi)". Tur 2 veri hattı (V2-20) şunu gösterdi: il kaza tablosu ve `sigortali` NACE'ye bağlı değil. Bu gerekçe θ_T için geçersiz, yalnız θ_W için geçerli.

**Önerilen plan metni:**
> "4. 2025 hariç. θ_W için gerekçe Tablo 1.11'in 2025'te Rev.2.1'e geçmesi; θ_T için yalnız tek yıla duyarlılık (il kaza tablosu ve zorunlu sigortalı NACE'ye bağlı değildir)."

### H2b-07 · P1 · Ana ön dönemdeki değiştirilebilirlik yüzdeliği planda yok

§5 "üst ucundadır (§11)" diyor. Ama §11.1 yalnız 2019–2022 değerini veriyor (%99,2). Birincil ön dönem 2017, 2019–2022 için değer 0,0536, %99,9 (bu tur, 2.000 çekiliş; tur 2'de 3.000 çekilişle aynı). §5 de "sonuç tablosunda yüzdelik verilir" diyor, ama yüzdeliğin hangi pencere ve kaç çekilişle hesaplanacağını sabitlemiyor.

**Öneri:** §11.1'e "ana ön dönem (2017, 2019–2022), zorunlu payda: 0,054, %99,9" satırı eklensin. §5'e "yüzdelik: B modelinin eğilim katsayısı, ana ön dönem, birincil 10.000 çekiliş" yazılsın.

### H2b-08 · P2 · A-03: açık `yillar` verilince 2018 için koruma yok

`imputasyon`, `olay_calismasi` ve `sdid_agrega`, `yillar` / `on_yillar` açıkça verildiğinde 2018'i kabul ediyor. Sağlamlık 6 ("2016 dahil") yıl listesi elle verilecek. `range(2016, 2026)` gibi bir yazım 2018'i sessizce sokar.

**Öneri:** `sonuc in {"kaza_g5p", "gig_gun"}` ve 2018 ∈ yıllar ise `ValueError`. Gerekirse `izin_2018=True` bayrağıyla açılsın. Bir de test.

### H2b-09 · P2 · Özetteki sayı ve M*'ın kapsamı

"Tek bir kestirici sonradan seçilmez" yazıyor, ama özette hangi sayının θ_T diye verileceği yazmıyor.

**Öneri:** "Özet ve ana tabloda A ve B yan yana, her biri RI aralığıyla ve karar tablosu cümlesiyle verilir; ortalama ya da birleştirilmiş tahmin verilmez. B için M* her durumda raporlanır."

### H2b-10 · P1 (usul) · Dondurulacak kod git'te izlenmiyor

`git status`: `src/deprem_isg/tahmin.py`, `src/deprem_isg/sektor.py`, `scripts/{plasebo_guc,tani_tablo17,zamanda_plasebo,build_sektor}.py`, `tests/test_tahmin.py`, `tests/test_sektor.py`, `reports/{guc_mde,tani_tablo17,zamanda_plasebo,sektor_kalite}.md`, `data/processed/{beklenen_std,il_sektor_sigortali,sektor_ulusal_grup}.csv` ve `requirements.lock` izlenmeyen dosyalar. Plan ve `requirements.txt` değişmiş ama commit edilmemiş.

**Öneri:** `plan-v1` etiketi, bu dosyaların commit'ini içermeli. Plan §14'e kod commit'i ile `data/interim/plasebo/*.npy` dosyalarının SHA-256'sı yazılmalı. Bu, dondurmadan sonra plasebo dağılımının değişmediğinin tek kanıtı olur. `B_imp.npy` ve `A0_imp.npy`, `tahmin.py`'nin son değişikliğinden önce yazılmış. Örnek çekilişlerde birebir aynı çıktılar, ama tek bir çalıştırmayla yeniden üretilip SHA'ları kaydedilmeleri temiz olur.

### H2b-11 · P2 · Küçük metin düzeltmeleri

- (a) §0: "Dondurma anına kadar görülmemiş olanlar: … tüm RI p-değerleri" ifadesi, aynı bölümde beyan edilen `olum` RI p'si (0,027) ile çelişiyor gibi okunuyor. Önerilen: "v0.2 kestiricileriyle hesaplanmış RI p-değerleri ve güven aralıkları".
- (b) §6: "plasebo dağılımları özdeştir (corr 1,00)" yerine "neredeyse aynıdır (corr 1,00; en büyük fark 0,003)".
- (c) §5 "CR1, G/(G−1)": kod yalnız G/(G−1) uyguluyor, (N−1)/(N−K) çarpanı yok. "G/(G−1) düzeltmeli küme-sağlam" demek daha doğru.
- (d) `reports/guc_mde.md` sütun başlığı "Kritik |θ|" aslında q_{0,975}. "Kritik (üst)" olmalı.
- (e) Plasebo dağılımı 49 kontrolle kuruluyor, gerçek analiz 60 kontrolle yapılacak. Bu, standart donör-içi plasebo tasarımının bilinen bir farkı; tek cümleyle §5'e yazılabilir.

---

## 8. Dondurmaya engel (P0) listesi

1. **H2b-01:** §7 b(M) = 4,5·M → 11,3·M (ya da Poisson ağırlıklı κ). "Tutucu" iddiası düzeltilir, M ızgarası güncellenir.
2. **H2b-02:** Holm ailesinde `kaza` ve θ_W için p kaynağı. B önerilir, ya da bu iki hipotez Holm dışına alınır. Karar yazılır. §11'e θ_W ön dönem tanısı eklenir.

Usul koşulu (P1, ama etiketten önce zorunlu): H2b-10, kodun commit'i ve `.npy` SHA'ları.

**Atıf notu.** Bu turda yalnız depodaki plan, raporlar, kod ve veri okundu. Rambachan–Roth (2023) Δ^SD/Δ^RM tanımları ve HonestDiD'in FLCI / koşullu prosedürü, R `synthdid` iç işlevleri (`fw.step`, `sc.weight.fw`, `sparsify`), Borusyak–Jaravel–Spiess imputasyon kestiricisi **genel bilgidir**. Bu turda kaynak metinleri açılmadı.
