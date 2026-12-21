# Denetim tur 2: Ön-analiz planı (TASLAK v0.1) denetimi

**Denetleyen:** bağımsız hakem (nedensel çıkarım ve ekonometri: DiD, SCM/SDID, randomizasyon çıkarımı, az sayıda tedavi birimi)
**Tarih:** 2026-12-21
**Denetlenen:** `docs/on_analiz_plani.md` (TASLAK v0.1, 2026-12-18)
**Bağlam:** `reviews/tur1_hakem.md`, `reviews/tur1_nedensel.md`, `reviews/tur1_resmi_istatistik.md`, `reports/veri_kalite_raporu.md` (§1–4 ve §6; grup ortalamalarını veren §5'e bakılmadı), `docs/veri_sozlugu.md`, `data/processed/panel_il_yil.csv`.

**Kör kural uygulandı.** Deprem-11'in 2023–2025 dönemine ait hiçbir etki tahmini hesaplanmadı. Deprem-11 verisi yalnız 2017–2022 yıllarıyla sınırlandırılarak (betikte `assert max(yil) == 2022`) ön dönem tanılarında kullanıldı. Bütün plasebo, güç ve MDE hesapları yalnız Donör-60 içinde yapıldı: Deprem-11 bu hesaplarda örneklemde yer almadı. Betikler depo dışında geçici klasörde (`<geçici-klasör>/common.py, placebo.py, imput.py, imp2.py, pre_diag.py, eyt.py, analyze.py`). Depoda bu rapor dışında hiçbir dosya değiştirilmedi.

**Uygulamalar.** Yazılımın kendisi yazıldı, paket kurulmadı.
- A: doymuş Poisson olay çalışması. İl + yıl sabit etkileri ve grup×yıl kuklaları var, referans 2022. İki yönlü IPF ile çözüldü; genel IRLS ile 1e-5 düzeyinde aynı sonucu verdi.
- B: A'ya tedavi grubuna özgü doğrusal eğilim (D×(t−2022)) eklendi, 2023–25 kuklaları doymuş. Bu aşamadaki tek denetim, kusursuz doğrusal sentetik veride eğilimin (0,04) ve 0,2'lik kaymanın birebir geri elde edilmesiydi.
- C: SDID. Arkhangelsky vd. (2021) algoritmasının genel bilgiye dayanan bir uyarlaması:
  - ζ = (N_tr·T_post)^{1/4}·σ̂, σ̂ = donör ön dönem birinci farklarının standart sapması.
  - Birim ve zaman ağırlıkları kesişim terimli simpleks üzerinde FISTA ile bulundu; ardından synthdid tarzı "max/4 altını sıfırla, yeniden çöz" seyrekleştirmesi uygulandı.
  - Tedavi serisi iki biçimde kuruldu: (i) agrega log(Σ kaza_g5p / Σ sigortalı), (ii) il log hızlarının ortalaması.
- Plasebo çekilişleri: tohum 20230206, Donör-60'tan 11'li (10.000 çekiliş) ve 4'lü (5.000 çekiliş) gruplar. Pseudo-tedavi grubu dışarıda kalan 49 (ya da 56) donöre karşı kestirildi. Dönem: 2017, 2019–2025.

---

## 1. Kısa hüküm

**Plan bu hâliyle dondurulmaya hazır değil. Aşağıdaki 9 P0 maddesi plana işlenirse dondurulabilir.** Sorunların hiçbiri veri toplamayı gerektirmiyor, biri dışında: θ_W için ulusal sektör hızlarının çıkarılması (P2-09).

Üç ana neden var:
1. **Beyan eksik (P2-01).** Birincil sonuç × birincil tedavi için 2024–25 tahminleri tur 1'de zaten raporlandı: eğilimsiz +0,183, eğilimli −0,052. Plan §0 bunları beyan etmiyor. Yorum kuralına göre A ile B'nin işaretleri ayrışırsa sonuç "belirsiz" olur, ve bu ayrışma büyük olasılıkla şimdiden biliniyor. Bu açıkça yazılmalı.
2. **A'nın randomizasyon çıkarımı (RI) değiştirilebilirlik varsayımına dayanıyor ve bu varsayım ön dönemde çöküyor (P2-02).**
   - Deprem-11'in ön dönem göreli eğilimi +0,054/yıl. Bu, 3.000 rastgele 11'li donör grubunun dağılımında 99,9. yüzdeliğe düşüyor (plasebo sd 0,017).
   - Eğilim sürerse A'daki yanlılık ≈ 0,054 × 2,5 ≈ 0,13 log olur. Bu, A'nın MDE'sinden (0,09) büyük.
   - Yani A'nın RI güven aralığı nedensel bir aralık değil, "paralel eğilim doğruysa" koşullu bir aralıktır.
3. **C (SDID) bağımsız bir üçüncü kanıt değil (P2-06).** Bu panelde zaman ağırlıklarının tamamı 2022'ye gidiyor (plasebo çekilişlerinin %97'sinde λ_2022 > 0,99). Birim ağırlıkları da neredeyse eşit. Sonuçta C, "2024–25 ile 2022 arasındaki ağırlıklı DiD"e indirgeniyor ve A ile korelasyonu 0,89. Kural fiilen "A ∧ B" kuralı.

Diğer P0'lar tanım boşlukları:
- RI prosedürü, p tanımı ve test ters çevirme (P2-04);
- A/B kestiricisinin kesin tanımı (P2-05; koordinatör sorusu);
- SDID'in ayrıntıları (P2-06);
- yorum kuralının tam karar tablosu (P2-03);
- Holm ailesinin hangi p ile kurulacağı (P2-07);
- MDE'nin tanımı (P2-08);
- θ_W verisinin bağımlılığı (P2-09).

**Donör plasebosundan MDE** (α = 0,05 iki yönlü, güç %80, pozitif yön, log ölçek; sonuç `kaza_g5p`):

| Kestirici | 11 il: plasebo sd | 11 il: MDE | 4 il (Ağır-4 ölçeği): MDE |
|---|---|---|---|
| A (doymuş PPML, referans 2022) | 0,032 | **0,092 (≈ %9,6)** | 0,144 |
| B (A + ön dönem doğrusal eğilimi) | 0,041 | **0,106 (≈ %11,2)** | 0,199 |
| C (SDID, agrega seri) | 0,030 | **0,082 (≈ %8,6)** | 0,134 |
| Birleşik kural (A, B, C aynı yönde reddeder) | — | **0,114 (≈ %12,1)** | 0,201 |

Birleşik kuralın sıfır hipotezi altındaki boyutu ≈ **0,001**: kural çok tutucu. Bu MDE'ler yalnız örnekleme ve atama belirsizliğini kapsıyor. Deprem-11'e özgü eğilim yanlılığı (≈ 0,13) bunun dışında.

---

## 2. Bulgular

Önem: **P0** = dondurmadan önce zorunlu; **P1** = önerilir; **P2** = isteğe bağlı.

### P2-01 · P0 · §0 beyanı eksik ve yanlış yönlendirici

**Bulgu.** §0, görülmüş sonuçları "`kaza`, `kaza_g5p` ve `olum` için ön dönem olay çalışması katsayıları ile ölüm için 2024–25 Poisson tahminleri" diye özetliyor. Oysa birincil sonuç `kaza_g5p` için, 11 illik tedavi grubu (o zamanki `ohal` = bugünkü `deprem11`) ve Donör-60 ile **2024–25 etki tahminleri de raporlandı**: eğilimsiz +0,183, Deprem-11 doğrusal eğilimiyle −0,052. Bunlar A ve B'nin yakın karşılıkları. Kullanıcı `kaza_g5p`'yi birincil sonuç olarak bu sayılar görüldükten sonra seçti (hakem `olum`'u önermişti). Bu durumda §4'teki yorum kuralı uyarınca "işaretler ayrışırsa belirsiz" sonucu büyük ölçüde önceden bilinmektedir. Plan "tahmin öncesi dondurulmuş" değil, kısmen "tahmin sonrası" bir plandır. Görülmemiş olan yalnız SDID tahmini, RI p-değerleri ve güven aralıkları.

**Kanıt.**
- `reviews/tur1_nedensel.md` §0 madde 1 ve N01: "`kaza_g5p` için aynı tahminler +0,183 ve −0,052".
- `reviews/tur1_hakem.md` doğrulama #6: "`kaza_g5p` (2018 hariç) için +0,183 → −0,052, N ile birebir".
- Plan §0'da bu iki sayı yok.

**Önerilen plan metni (§0'a):**
> "Birincil sonuç `kaza_g5p` ve birincil tedavi grubu Deprem-11 için 2024–25 statik Poisson tahminleri tur 1 denetiminde görülmüştür: eğilimsiz +0,183, Deprem-11'e özgü doğrusal eğilimle −0,052 (`reviews/tur1_nedensel.md` N01; `reviews/tur1_hakem.md` #6). Birincil sonuç bu sayılar görüldükten sonra seçilmiştir. Bu nedenle A ve B tahminlerinin işaretlerinin ayrışması büyük olasılıkla önceden bilinmektedir. Dondurma tarihine kadar görülmemiş olanlar: SDID (C) tahmini, tüm RI p-değerleri ve güven aralıkları, θ_W, ikincil sonuçların ön-kayıtlı spesifikasyonlarla tahminleri. Okur birincil bulguyu bu bilgiyle değerlendirmelidir."

### P2-02 · P0 · Değiştirilebilirlik: Deprem-11'in ön dönem eğilimi donör plasebolarının dışında

**Bulgu.** RI geçerliliği, Deprem-11'in kestirim hatasının rastgele 11'li donör gruplarının hatasıyla aynı dağılımdan geldiği varsayımına dayanır. Bu varsayım ön dönemde sınanabilir ve reddediliyor. Ayrıca Deprem-11'in kaza sayısı rastgele gruplardan düşük. Bu yüzden A'nın RI aralığı nedensel bir aralık değil, yalnız "Deprem-11'in eğilimi donörlerinkiyle aynı" varsayımı altında koşullu bir aralık olarak yorumlanabilir.

**Kanıt (yalnız 2017–2022 verisi):**

| Ölçü | Değer |
|---|---|
| Deprem-11 ön dönem ES (referans 2022) | 2017 −0,274; 2019 −0,186; 2020 −0,095; 2021 −0,089 |
| Deprem-11 PPML ön dönem eğilimi | **+0,0536/yıl** |
| 3.000 rastgele 11'li donör grubunun eğilim dağılımı | ort. +0,003, sd 0,017 |
| Deprem-11'in bu dağılımdaki yeri | **%99,9** |
| Eğilim sürerse A'ya yanlılık (≈ 0,054 × 2,5 yıl, 2022'den 2024,5'e) | ≈ **0,13** |
| Deprem-11'in 5 yıllık ön dönem sigortalı toplamı | rastgele grupların medyanında (%47 yüzdelik) |
| Deprem-11'in 5 yıllık ön dönem `kaza_g5p` toplamı | %14,5 yüzdelik: hızı düşük, sayısı az |

Ön dönem hız düzeyleri (100 bin sigortalı başına `kaza_g5p`) de çok farklı. Deprem-11 içinde Şanlıurfa 114, Osmaniye 1.000. Donörlerde aralık 96–3.309, medyan 663.

Plasebo sd'si grubun ön dönem sayısına bağlı. A için sayı tertillerine göre: düşük 0,034, orta 0,033, yüksek 0,023. Deprem-11 düşük tertilde olduğundan sd'si ortalamadan ≈ %6 büyük; bu fark küçük.

**Önerilen plan metni (§5'e):**
> "RI, Deprem-11 ile rastgele 11'li donör gruplarının değiştirilebilir olduğunu varsayar. Ön dönemde Deprem-11'in göreli eğilimi (+0,054/yıl) plasebo eğilim dağılımının %99,9 yüzdeliğindedir. Bu yüzden A'nın RI aralığı 'paralel eğilim varsayımı altında' etiketiyle verilir. Her kestirici için, Deprem-11'in ön dönem eğiliminin plasebo dağılımındaki yüzdeliği sonuç tablosunda raporlanır. Duyarlılık olarak koşullu RI uygulanır: yalnız ön dönem `kaza_g5p` toplamı Deprem-11'inkinin ±%50'si içinde kalan 11'li gruplar çekilir. Değiştirilebilirliği eğilime göre koşullamak B'nin işidir; A için ek bir eğilim koşullaması yapılmaz."

### P2-03 · P0 · Yorum kuralı eksik tanımlı; boyutu ve gücü

**Bulgu.**
- **Kural yalnız iki durumu kapsıyor:** "hepsi aynı işaret ve hepsi anlamlı" ile "işaretler ayrışıyor". Arada kalan durumlar tanımsız:
  - aynı işaret, bir kısmı anlamlı;
  - aynı işaret, hiçbiri anlamlı değil;
  - farklı işaret ama ayrışan tahmin sıfıra çok yakın.
- **Kural çok tutucu.** Sıfır hipotezi altında üçünün aynı yönde birlikte reddetme olasılığı (birleşik boyut) 0,001. Pozitif yönde %80 güce ulaşılan etki 0,114; tek başına A için bu değer 0,092.
- **C, A'nın ağırlıklı versiyonu gibi davranıyor** (P2-06), bu yüzden kural fiilen "A ∧ B".
- **B'nin varyansı.** B'de eğilim 5 ön dönem noktasından tahmin edilip ≈ 2,5 yıl ileriye uzatılıyor. Plasebo eğilim sd'si 0,017, B'nin sd'si A'nınkinin 1,29 katı. Eğilim her plaseboda yeniden tahmin edilmeli; bu hesapta öyle yapıldı ve B'nin plasebo dağılımı eğilim tahmin belirsizliğini içeriyor. Plan bunu söylemiyor.

**Kanıt (10.000 çekiliş, 11'li):**
- Korelasyonlar: A–B 0,28; A–C 0,89; B–C 0,37.
- Herhangi birinin reddetmesi %12,2; üçünün aynı yönde birlikte reddetmesi %0,1.
- Güç (A / B / C / üçü birlikte):

| τ | A | B | C | Birleşik |
|---|---|---|---|---|
| 0,08 | 0,69 | 0,64 | 0,78 | 0,48 |
| 0,10 | 0,87 | 0,76 | 0,92 | 0,68 |
| 0,12 | 0,97 | 0,87 | 0,99 | 0,84 |

**Önerilen plan metni (§4 yorum kuralı yerine):**
> "Her kestirici (A, B, C) için iki yönlü %5 RI testi ve test ters çevrilerek %95 aralık verilir. Eğilim B'de her plasebo çekilişinde yeniden tahmin edilir. Karar tablosu:
> (1) üçü aynı işarette ve üçünün aralığı 0'ı dışlıyor → 'etki var (eğilim varsayımına sağlam)';
> (2) üçü aynı işarette, en az biri 0'ı dışlıyor ama hepsi değil → 'yön tutarlı, kanıt eğilim varsayımına bağlı'; hangi kestiricilerin anlamlı olduğu yazılır;
> (3) üçü aynı işarette, hiçbiri 0'ı dışlamıyor → 'etki saptanamadı'; MDE ile birlikte raporlanır;
> (4) A ve B farklı işarette → 'ön dönem eğilim varsayımına bağlı, belirsiz'; ayrıca B'nin aralığı ve Rambachan–Roth Δ^SD bozulma değeri (P2-10) raporlanır.
> Birleşik kuralın sıfır altındaki boyutu donör plasebosunda ≈ 0,001, %80 güçteki MDE'si 0,114 log'dur (§5). C, zaman ağırlıkları fiilen 2022'de toplandığı için A'dan bağımsız bir kanıt sayılmaz (§4 C)."

### P2-04 · P0 · RI prosedürü, p tanımı, test ters çevirme, C(60,11)

**Bulgu.**
- **(a) Örneklem belirsiz.** Plasebo hesaplarında gerçek Deprem-11'in örneklemde kalıp kalmayacağı yazmıyor. Kalırsa kontrol grubu sonuç döneminde "tedavi görmüş" iller içerir. Doğru yol, Deprem-11'i her plasebodan çıkarmak: 11 pseudo-tedavi il, 49 kontrol il.
- **(b) İki yönlü p tanımı.** |θ_pl| ≥ |θ̂| tanımı dağılım 0 etrafında simetrikse doğrudur. Bu varsayım kısmen tutuyor:
  - A: ort. +0,002, %2,5 / %97,5 = −0,056 / +0,065;
  - B: ort. −0,006, %2,5 / %97,5 = −0,091 / +0,063, sola çarpık.
- **(c) Test ters çevirme tanımsız.** Hangi etki modeli varsayılacağı yazmıyor. Log ölçekte tüm Deprem-11 illerinde 2024 ve 2025 için sabit çarpımsal kayma (sayılar e^{θ0} ile ölçeklenir) en doğal seçim. İmputasyon kestiricisinde (P2-05) bu kayma kestirimi tam olarak θ0 kadar kaydırır. Hata ≤ 1e-12, plasebo dağılımı θ0'a bağlı değil. Bu durumda güven aralığı kapalı biçimde [θ̂ − q_{0,975}, θ̂ − q_{0,025}] olur.
- **(d) Çekiliş sayısı yeterli.** C(60,11) = 342.700.125.300. 10.000 çekiliş (iadeli ya da iadesiz; çakışma olasılığı ihmal edilebilir) p = 0,05 civarında Monte Carlo SE ≈ 0,0022 verir.
- **(e) SDID uyumu.** C için RI, SDID'in kendi plasebo varyans yöntemiyle aynı şey olmalı: 11 pseudo-tedavi il seçilir, gerçek tedaviyle **aynı biçimde agregalanır**, kalan 49 kontrol kullanılır. Genel bilgiye göre bu yöntem N_co > N_tr ister (60 > 11, sağlanıyor).
  - Tedavi tek bir agrega birim gibi ele alınıp plasebo tek il ile kurulursa varyans çok yanlış çıkar. Tek bir ilin gürültüsü 11 ilin agregasından kat kat büyük.

**Önerilen plan metni (§5'e):**
> "RI: Deprem-11 bütün plasebo hesaplarından çıkarılır. Her çekilişte Donör-60'tan iadesiz 11 il pseudo-tedavi, kalan 49 il kontrol olur. Model, eğilim tahmini (B), SDID ağırlıkları ve ζ dahil tüm adımlar her çekilişte yeniden uygulanır. 10.000 çekiliş, tohum 20230206, numpy `default_rng`. İki yönlü p = min{1, 2·min[(1 + #{θ_pl ≥ θ̂})/(R + 1), (1 + #{θ_pl ≤ θ̂})/(R + 1)]}. Güven aralığı, sabit çarpımsal etki (H0: Deprem-11'in 2024 ve 2025 sayıları e^{θ0} ile ölçeklenmiş) varsayımıyla test ters çevrilerek kurulur. İmputasyon kestiricisinde bu, [θ̂ − q_{0,975}, θ̂ − q_{0,025}] aralığına eşittir; q plasebo dağılımının yüzdelikleridir. Ağır-4 heterojenliği için C(60,4) = 487.635 atamanın tamamı kullanılır."

### P2-05 · P0 · A ve B'nin kesin kestiricisi (koordinatör sorusu): imputasyon birincil

**Soru.** B modeli (il FE + yıl FE + D×(t−2022) + D×1[t = k], k ∈ {2023, 2024, 2025}) havuzlanmış PPML ile uygulandığında eğilim katsayısı sonra dönem verisinden tam bağımsız değil. Tedavi illerinin 2024–25 sayıları 3 ile çarpılınca eğilim 0,02537'den 0,02525'e değişiyor. Birincil olarak imputasyon mu, havuzlanmış model mi?

**Yanıt: koordinatörün tespiti doğru.** Doymuş PPML'de tedavi illerinin il sabit etkileri sonra dönem gözlemlerini de kullanıyor. Kukla katsayısının skoru il bazında değil grup toplamında sıfırlanıyor, bu yüzden çarpımsal kayma tam aktarılmıyor. Ölçtüğüm büyüklük şöyle (2.000 donör plasebosu, pseudo-tedavi illerinin 2024–25 sayıları e^{0,2} ile çarpıldı):

| Kestirici | Kayma hatası, en büyük mutlak | Eğilim değişimi, en büyük mutlak | 2.000 çekilişte plasebo sd |
|---|---|---|---|
| Doymuş PPML A | 0,0002 | — | 0,0312 |
| Doymuş PPML B | 0,0002 | 0,0001 | 0,0410 |
| İmputasyon A (referans = ön dönem ortalaması) | 0 (≤ 1e-12) | — | **0,0590** |
| İmputasyon A (tedavi×ön dönem kuklaları, referans 2022) | 0 | — | 0,0305 |
| İmputasyon B | 0 (≤ 1e-12) | — | 0,0411 |

- Doymuş ve imputasyon B arasında korelasyon 0,9999.
- İmputasyon A'nın 2022 referanslı sürümü ile doymuş A arasında korelasyon 0,9998, en büyük fark 0,0017 (300 çekiliş).

**Sayısal fark ihmal edilebilir; asıl tuzak referans dönemi.**
- Eğilimsiz düz imputasyon (il + yıl FE, tedavi illerinin yalnız ön dönemi) karşı-olgusal düzeyi 5 ön dönem yılının ortalamasına bağlar (merkez ≈ 2019,8). Bu, planın "referans 2022" tanımından farklı bir kestirim hedefidir.
- Plasebo sd'si 0,031'den 0,059'a çıkar. Neden: donörler arası eğilim heterojenliği 4,7 yıl dışdeğerlenir.
- Deprem-11'in ön dönem eğilimi (+0,054/yıl) altında yanlılık da ≈ 0,13'ten ≈ 0,25'e çıkar.

**Öneri: imputasyon (Borusyak–Jaravel–Spiess tarzı, genel bilgi) A ve B'de birincil olsun**, ama A'nın referansı 2022'de tutulsun. Üç gerekçe:
1. Sabit etki altında kestirim tam olarak θ0 kadar kayar. Bu sayede test ters çevirme kapalı biçimdedir ve yeniden kestirimle birebir aynıdır (P2-04c).
2. Tedavi illerinin sonra dönem sayıları karşı-olgusala hiç girmez. Bu, "eğilim yalnız ön dönemden" cümlesini gerçekten doğru yapar.
3. A ve B aynı çerçevede kurulur.

**RI'ya etkisi.** Plasebo dağılımı pratikte değişmez (yukarıdaki sd'ler), p ve aralık en fazla 0,002 düzeyinde oynar. Asıl kazanım tanımsal kesinlik.

**Önerilen plan metni (§4'e, kesin cümle):**
> "A ve B imputasyon kestiricisiyle hesaplanır. Poisson modeli (offset log `sigortali`) yalnız tedavi görmemiş gözlemlerde kurulur: Donör-60'ın tüm yılları ve Deprem-11'in 2017, 2019–2022 yılları. Modeller:
> A: il FE + yıl FE + D×1[t = k], k ∈ {2017, 2019, 2020, 2021} (referans 2022);
> B: il FE + yıl FE + D×(t − 2022).
> Deprem-11'in 2023, 2024 ve 2025 gözlemleri için μ̂ tahmin edilir; θ_k = log(Σ_{i∈D11} y_ik / Σ_{i∈D11} μ̂_ik), θ_T = (θ_2024 + θ_2025)/2. Doymuş PPML olay çalışması yalnız ön dönem katsayılarının grafiği için kullanılır; iki kestirim arasındaki fark ≤ 0,002 log beklenir ve raporlanır."

### P2-06 · P0 · SDID (C) tasarımı: boşluklar ve dejenere zaman ağırlıkları

**Bulgu ve kanıt.**
- **(a) Tedavi serisi tanımsız.** "Deprem-11 birlikte" agrega seri mi, il log hızlarının ortalaması mı, belli değil. İkisi farklı kestirim hedefleri ve farklı güç verir:

| Tedavi serisi | Plasebo sd (11 il) | MDE |
|---|---|---|
| Agrega: log(Σy/Σsigortalı) | 0,030 | 0,082 |
| İl log hızları ortalaması | 0,058 | 0,154 |

  4 ilde 0,047'ye karşı 0,091. Agrega seri, A ve B'nin sayı ağırlıklı kestirim hedefiyle de uyumlu.
- **(b) 2023 tanımsız.** Hem ön hem sonra dönemden çıkarılmalı; T_post = 2 olur.
- **(c) σ̂ ve ζ.** σ̂, donörlerin ön dönem birinci farklarından hesaplanıyor. 2018 boşluğu yüzünden 2017→2019 farkı iki yıllık. σ̂ = 0,221, ζ = (11·2)^{1/4}·σ̂ = 0,478. Bu ridge cezası çok büyük:
  - Deprem-11 için birim ağırlıkları neredeyse eşit: 41 donör sıfırdan büyük, etkin N = 36,4, en büyük ağırlık 0,041 (Bitlis, Bolu, Yalova, Konya …).
  - Plasebolarda etkin N medyanı 45,9 / 49.
  - Ağırlıklandırmadan sonra ön dönem farkı yine +0,026/yıl eğilim taşıyor (eşit ağırlıkta +0,065/yıl).
- **(d) Zaman ağırlıkları dejenere.** Deprem-11 için λ = (0, 0, 0, 0, 1). Plasebo çekilişlerinin %96,9'unda λ_2022 > 0,99. Sonuç olarak C ≈ "2024–25 − 2022" ağırlıklı DiD. A ile korelasyon 0,89. Bağımsız bir kanıt değil, ve ön dönem eğilimini düzeltmiyor (eğilim düzeltmesi B'nin işi).
- **(e)** Sonuç olarak C'nin üçlü kurala eklenmesi kanıtı artırmıyor (P2-03).

**Önerilen plan metni (§4 C'ye):**
> "C: SDID. Sonuç log(Σ_{i∈G} kaza_g5p / Σ_{i∈G} sigortalı); tedavi serisi Deprem-11'in agregası, kontroller tek tek Donör-60 illeri. Ön dönem 2017, 2019, 2020, 2021, 2022. Sonra dönem 2024 ve 2025. 2023 örneklemden tamamen çıkarılır. ζ = (11·2)^{1/4}·σ̂; σ̂ = donörlerin ardışık gözlenen ön dönem yılları arasındaki farklarının standart sapması (2017→2019 farkı da dahil, bir kez). Zaman ağırlıkları için ζ_λ = 1e-6·σ̂. Ağırlıklar synthdid algoritmasıyla bulunur (Frank–Wolfe ya da eşdeğer, seyrekleştirme adımı dahil); kullanılan yazılım ve sürüm kaydedilir. Birim ağırlıkları (etkin N), zaman ağırlıkları ve ağırlıklı ön dönem farkının eğilimi raporlanır. Zaman ağırlıkları tek yıla toplanırsa C, A'nın ağırlıklı sürümü olarak yorumlanır. Varyans/RI P2-04'teki gibidir. İl log hızları ortalaması üzerinden SDID yalnız sağlamlık analizidir."

### P2-07 · P0 · Holm ailesi: hipotez başına tek p; ikincil spesifikasyonlar tanımsız

**Bulgu.** Holm hipotez başına **tek bir p** ister. Plan ise şöyle diyor:
- `kaza` için "A ve B birlikte";
- `olum` ve `gig_gun/kaza` için "aynı model" (A mı, A+B+C mi belli değil);
- θ_W'nin kestiricisi belirtilmemiş.

Ayrıca:
- `olum` sayılarında sıfırlar var: Donör-60'ta 2017–2025 arasında 8 il-yıl hücresi 0. Bu yüzden log hız SDID'i tanımsız; plasebo betiğim bu noktada durdu. `olum` için C uygulanamaz.
- `gig_gun/kaza` için sonuç, sonuçtan etkilenen bir paydaya (`kaza`) koşullanıyor. Hafif kaza bildirimi artarsa ortalama gün düşer. Bu ancak betimsel yorumlanabilir.

**Önerilen plan metni (§6'ya):**
> "İkincil aile (Holm, m = 4). Her hipotez için p, A kestiricisinin RI p-değeridir. `kaza` için B de raporlanır, ama Holm'a girmez.
> (1) `olum`: A, ön dönem 2017–2022 (2018 dahil); C uygulanmaz (sıfır sayımlar).
> (2) `kaza`: A.
> (3) `gig_gun`: Poisson, offset log(`kaza`), 2018 hariç. Betimsel yorumlanır (koşullu sonuç).
> (4) θ_W: A, offset log(E_std).
> Holm, birincil karar tablosundan bağımsız uygulanır; ikinciller birincil hipotezi değiştirmez."

### P2-08 · P0 · Güç ve MDE: yöntem ve sayılar

**Bulgu.** §5 "MDE plasebodan hesaplanır" diyor ama istatistiği, α'yı, yönü ve kestiriciyi tanımlamıyor. Plasebo dağılımı asimetrik olduğu için 2,8·sd yaklaşımı yerine yüzdelik tanımı daha doğru:
- MDE+ = q_{0,975} − q_{0,20}
- MDE− = q_{0,80} − q_{0,025}

Bu tanım, sabit etki altında plasebo dağılımının olduğu gibi kaydığını varsayar (imputasyonda bu kayma tam; P2-05).

**Kanıt (`kaza_g5p`, 10.000 çekiliş, 11'li):**

| Kestirici | sd | q_{0,025} | q_{0,975} | MDE+ | MDE− | 2,8·sd |
|---|---|---|---|---|---|---|
| A | 0,0318 | −0,056 | 0,065 | **0,092** | 0,086 | 0,089 |
| B | 0,0411 | −0,091 | 0,063 | **0,106** | 0,122 | 0,115 |
| C (agrega) | 0,0300 | −0,062 | 0,051 | **0,082** | 0,084 | 0,084 |
| Birleşik kural | — | — | — | **0,114** | — | — |

- 4'lü çekilişler (5.000; Ağır-4 ölçeği): MDE+ A 0,144, B 0,199, C 0,134, birleşik 0,201.
- Bu MDE'ler değiştirilebilirlik altında geçerli. Deprem-11'e özgü eğilim (P2-02) A ve C'de ek bir yanlılıktır (≈ 0,13 ve ≈ 0,07), MDE ile karıştırılmamalı.

**Önerilen plan metni (§5 "Güç" yerine):**
> "Güç (dondurma öncesi, yalnız Donör-60 plasebosu; 10.000 çekiliş, tohum 20230206). Sabit çarpımsal etki altında, iki yönlü α = 0,05 ve %80 güçle MDE+ = q_{0,975} − q_{0,20}. Değerler: A 0,092 log (%9,6), B 0,106 log (%11,2), C 0,082 log (%8,6), birleşik karar kuralı 0,114 log (%12,1). Ağır-4 için: 0,14 / 0,20 / 0,13 / 0,20. Bu MDE'ler Deprem-11'in ön dönem eğiliminden doğabilecek yanlılığı içermez. Anlamsız sonuç güven aralığıyla raporlanır."

### P2-09 · P0 · θ_W verisi panelde yok; plan buna açıkça bağlı olmalı

**Bulgu.** Panelde `insaat_sigortali` ve `sigortali` var, yani il × {inşaat, diğer} sigortalı hesaplanabilir. Ama E_std için gereken **ulusal sektör-yıl `kaza_g5p` hızları** panelde ve kodda yok:
- `src/`, `scripts/` ve `data/processed/` içinde "sektör", "E_std", "Tablo 1.7" araması kontrol kaydı dışında sonuç vermedi.
- Tur 1 hakem eylemi H-06 açık.

Ek sorunlar:
- **SGK'nın NACE kırılımlı tablolarında 5+ gün iş göremezlik kırılımının olup olmadığı bu denetimde doğrulanamadı.** Yoksa θ_W, "tüm kaza" sektör RR'siyle kurulur. Bu, `kaza_g5p` için ek bir varsayım.
- Ulusal hızlar Deprem-11'i de içeriyor (2025 ulusal inşaatın ≈ %20'si) ve bu θ_W'yi sıfıra çeker (tur 1 hakem §3.5).
- B3 sektör tabloları 2024'te, B1 Tablo 1.11 ise 2025'te Rev.2.1'e geçti.

**Önerilen plan metni (§2 θ_W ve §6'ya):**
> "θ_W için E_std_{it} = sigortalı^{inş}_{it}·r^{inş}_t + (sigortalı_{it} − sigortalı^{inş}_{it})·r^{diğer}_t. r_{s,t} = ulusal `kaza_g5p` / ulusal sigortalı, sektör s, yıl t. Kaynak B3 Tablo [numara dondurmadan önce yazılır], NACE 41–43 ile diğerleri. Ulusal tabloda 5+ gün kırılımı yoksa r, tüm kaza hızlarından alınır ve bu varsayım θ_W'nin etiketine yazılır. Bu serilerin çıkarılması ve Σ sektör = ulusal toplam kontrolü dondurmadan önce tamamlanır. Tamamlanamazsa θ_W keşifsel bölüme taşınır ve Holm ailesi m = 3 olur. Bu karar dondurma anında plana yazılır, sonradan değiştirilmez."

### P2-10 · P1 · Rambachan–Roth: 2018 boşluğu, M̄ ve hangi kısıt

**Bulgu.**
- Deprem-11'in ön dönem ES katsayıları (yalnız 2017–2022 verisi): −0,274 / −0,186 / −0,095 / −0,089 / 0.
- Ardışık farklar: 0,088 (2017→2019, **iki yıllık**), 0,090, 0,007, 0,089.
- **Göreli büyüklük kısıtı (Δ^RM).** M̄ = 1 olduğunda sonra dönemde yıllık ≈ 0,09'luk sapmaya izin verir. θ_T'nin (2024–25 ortalaması, 2022'ye göre ≈ 2,5 adım) yanlılık sınırı ≈ ±0,225·M̄ olur:
  - M̄ = 0,5 → ±0,11
  - M̄ = 1 → ±0,22
  - M̄ = 2 → ±0,45

  Üçü de MDE'nin (≈ 0,09) çok üstünde. RM kısıtı burada **bilgi vermez**; aralığın 0'ı içermesi önceden neredeyse kesin.
- **Pürüzsüzlük kısıtı (Δ^SD, eğimdeki değişime sınır) daha uygun.** M = 0, B'deki doğrusal dışdeğerlemeye eşittir.
- **Boşluk sorunu.** HonestDiD (R; genel bilgi) eşit aralıklı dönem varsayar. 2018 boşluğu kısıt matrisinin elle kurulmasını gerektirir.
- **Kovaryans.** İl kümeli sandviç kovaryansı 11 tedavi kümesiyle aşağı yanlı.

**Önerilen plan metni (§4'e):**
> "Rambachan–Roth duyarlılığı birincil olarak Δ^SD (pürüzsüzlük) ile verilir. M ∈ {0; 0,01; 0,02; 0,04} log/yıl², ayrıca aralığın 0'ı içermeye başladığı bozulma değeri M*. Δ^RM, M̄ ∈ {0,5; 1; 2} ile ikincil olarak raporlanır; bu tasarımda bilgi vermeyeceği önceden not edilir. Zaman ekseni takvim yılıdır. 2017→2019 farkı iki yıllık kabul edilir ve kısıtlar yıllık birime ölçeklenir. β vektörünün kovaryansı Donör-60 plasebo çekilişlerinin (ön ve sonra dönem β'ları) ampirik kovaryansından alınır. Uygulama: [R HonestDiD sürüm x / Python uyarlaması] dondurma anında yazılır."

### P2-11 · P1 · 2023 EYT payda kırılması ve stajyer/çırak kapsamı

**Bulgu.**
- **(a) EYT kırılması.** Donörlerde 2022→23 Δlog sigortalı medyanı −0,061, IQR −0,085…−0,030, en düşük −0,189, en yüksek +0,006.
  - Donörlerde bu şok ile 2022→(2024–25) `kaza_g5p` log hız değişimi arasındaki korelasyon r = +0,20 (Spearman 0,14, eğim +0,87).
  - Payda düşüşünün oranı mekanik olarak şişirdiğine dair bir iz yok: mekanik şişirme negatif eğim beklerdi.
  - Ama Deprem-11'de 2023 payda değişimi deprem kaynaklı iş kaybıyla iç içe; EYT payı ayrıştırılamaz.
- **(b) Sabit 2022 paydası** (§8.3) hız değil, sayım değişimini ölçer. Yeniden yapımın istihdam artışını etkiye katar; tur 1'de `kaza` için offset'siz/nüfus sonuçları offsetli olanın ≈ 3 katı çıkmıştı. "Sağlamlık" değil, "farklı kestirim hedefi" olarak etiketlenmeli.
- **(c) Stajyer/çırak kapsamı.** Stajyer + çırak / zorunlu oranı ön dönemde OHAL'de %12,0 → %21,4, donörlerde %9,3 → %10,7 (tur 1 hakem #14). Pay bu grupları içeriyorsa, `kaza_g5p`'deki ön dönem yakınsamasının bir kısmı yapay olabilir. Bu, A ile B'den hangisinin inanılır olduğunu doğrudan etkiler.
  - **Bu, dondurmadan önce kör kuralı bozmadan sınanabilir:** Tablo 1.7 aktif 4/1-a paydasıyla 2019–2022 ön dönem eğilimi yeniden hesaplanır.

**Önerilen plan metni (§8 ve §10'a):**
> "Dondurmadan önce B1 Tablo 1.7'den il × {zorunlu, stajyer-kursiyer, çırak, aktif 4/1-a} 2019–2025 çıkarılır. Deprem-11'in yalnız ön dönem (2019–2022) `kaza_g5p` eğilimi aktif 4/1-a paydasıyla yeniden hesaplanır; sonuç dondurulan plana yazılır. Sağlamlık: aktif 4/1-a paydası, ön dönem 2019–2022 (4 yıl) ile A ve B. 'Sabit 2022 paydası' ve 'nüfus paydası' sayım/yük etkisi olarak etiketlenir, θ_T'nin sağlamlığı sayılmaz. 2023 EYT kırılmasının iller arası farkı Deprem-11'de deprem şokundan ayrıştırılamaz; bu bir sınırlılık olarak yazılır."

### P2-12 · P1 · Kestirim hedefinin ağırlıklandırması

**Bulgu.** A ve B'nin imputasyon biçimindeki kestirim hedefi ve C'nin agrega serisi, illeri **sayı (ya da sigortalı) ağırlıklı** havuzlar. Bu yüzden Deprem-11 içinde Gaziantep ve Adana baskın olur. Eşit il ağırlığı farklı bir kestirim hedefi verir ve gürültüsü belirgin biçimde fazladır (C için sd 0,058'e karşı 0,030). Ön dönem hız düzeyleri il arasında 9 kat değişiyor (Şanlıurfa 114, Osmaniye 1.000 / 100 bin).

**Önerilen plan metni (§2'ye):**
> "θ_T, Deprem-11 illerinin havuzlanmış (sayı ağırlıklı) ciddi kaza hızının karşı-olgusala log oranıdır. Eşit il ağırlıklı sürüm (il log hızları ortalaması) yalnız sağlamlıkta raporlanır."

### P2-13 · P1 · Diğer sabitlenmemiş kararlar

**Bulgu ve önerilen plan metni:**
1. **Heterojenlik katmanları.** "Tertiller dondurma anında" yerine listeler şimdi yazılmalı. Tur 1 N07'deki doğal kırılıma göre:
   - Ağır-4: Hatay, Kahramanmaraş, Adıyaman, Malatya;
   - Orta-4: Osmaniye, Elazığ, Kilis, Gaziantep;
   - Hafif-3: Diyarbakır, Şanlıurfa, Adana.

   11 il tertile eşit bölünmez. Ağır-4 MDE'si 0,13–0,20 (P2-08).
2. **Leave-one-out.** Her Deprem-11 ili sırayla çıkarılır; Hatay ve Elazığ (2020 Sivrice) ayrıca adlandırılır. Uç değerler silinmez, kırpılmaz.
3. **Sıfır sayımlar.** `kaza_g5p`'de Donör-60'ta sıfır yok (en küçük 7). Deprem-11 ön döneminde de sorun beklenmez. `olum`'da sıfırlar var: yalnız Poisson kullanılır (P2-07).
4. **Destekleyici çıkarım.** "İl kümeli SE: CR1, 71 küme, yalnız destekleyici" ve "Conley–Taber: donör kalıntılarından, aynı A kestiricisiyle" diye belirtilmeli.
5. **2016.** Yalnız sağlamlık (§8.6) olarak doğru. 2016 `insaat_sigortali` revize edilmediği için θ_W'de 2016 kullanılmaz.
6. **Kestirim hedefi ve 2023.** A ve B'de 2023 ayrı katsayı (θ_2023). Bu, yeniden yapım değil "deprem + bildirim kesintisi" olarak etiketlenir. C'de 2023 dışarıda.
7. **İl bazında küçültülmüş tahmin.** Yöntem yazılmalı (ör. Poisson–gamma hiyerarşik ya da ampirik Bayes), aksi hâlde bu adım araştırmacıya serbestlik bırakır.
8. **Yazılım ve sürüm.** Dondurmadan önce `requirements.lock` ile çalışma ortamı sabitlenmeli (tur 1 H-20).

### P2-14 · P2 · Zamanda plasebo

**Bulgu.** Ön dönem kısa (5 yıl). 2021'de sahte tedavi (ön dönem 2017–2020, "sonra" dönem 2021–2022) yalnız 3 ön dönem yılıyla mümkün; B için eğilim tahmini zayıf olur. Yine de A ve C için yapılabilir ve tamamen ön dönem verisiyle dondurmadan önce çalıştırılabilir.

**Önerilen plan metni:**
> "Zamanda plasebo: sahte tedavi yılı 2021, ön dönem 2017, 2019, 2020, sonra dönem 2021–2022. A ve C uygulanır, B yalnız betimsel. Dondurma öncesinde hesaplanıp plana eklenir."

---

## 3. Kullanıcıya sorulacak kararlar

1. **Birincil sonuç yeniden düşünülsün mü?** `kaza_g5p`'nin 2024–25 eğilimsiz ve eğilimli tahminleri görüldü ve işaretleri ayrışıyor (P2-01). Deprem-11'in ön dönem eğilimi donör dağılımının %99,9 yüzdeliğinde (P2-02). Yazılı yorum kuralıyla birincil sonucun büyük olasılıkla "belirsiz" çıkacağı şimdiden öngörülebilir.
   - (a) `kaza_g5p` birincil kalsın, bu durum §0'da açıkça beyan edilsin.
   - (b) Birincil sonuç `olum` olsun (tur 1 hakem önerisi; ön dönemi paralel). Ancak `olum`'un 2024–25 tahminleri de görüldü (+0,150), yani o da tahmin sonrası bir seçim olur.
   - **Önerim: (a).** Seçim zaten yapıldı ve görüldü. Sonradan değiştirmek ikinci bir araştırmacı serbestliği olur. Dürüst beyan (P2-01) ile karar tablosu (P2-03) yeterli.
2. **C (SDID) üçlü kuralda kalsın mı?** Bu panelde C, A'nın ağırlıklı sürümü gibi davranıyor (korelasyon 0,89, λ = 2022).
   - (a) Kalsın; rolü "A'nın ağırlıklı sürümü" diye yazılsın.
   - (b) Kuraldan çıksın, eş tahminci olarak raporlansın; kural A ∧ B olsun.
   - **Önerim: (a).** Başlıktaki "sentetik fark-içinde-farklar" iddiasıyla uyumlu, ve sınırlılık açıkça yazılınca okuru yanıltmaz.
3. **θ_W verisi dondurmadan önce çıkarılsın mı?**
   - (a) Evet; dondurma birkaç gün gecikir.
   - (b) Hayır; θ_W keşifsel bölüme taşınsın, Holm ailesi m = 3 olsun.
   - **Önerim: (a).** Kompozisyon kanalı, projenin en savunulabilir bulgusunu taşıyor (tur 1).
4. **Tablo 1.7 aktif 4/1-a ön dönem tanısı dondurmadan önce yapılsın mı?** (P2-11c) **Önerim: evet.** Yalnız ön dönem verisi kullanır, kör kuralı bozmaz, ve A ile B'den hangisinin daha inanılır olduğuna dair dondurma öncesi tek bilgi kaynağıdır.

---

**Atıf notu.** Bu turda yalnız depo içindeki raporlar ve panel okundu. Arkhangelsky vd. (2021) SDID algoritması, ζ formülü ve plasebo varyans koşulu; Borusyak–Jaravel–Spiess imputasyon kestiricisi; Rambachan–Roth (2023) Δ^RM / Δ^SD kısıtları; Ferman–Pinto ve Conley–Taber yöntemleri; HonestDiD/synthdid yazılım ayrıntıları **genel bilgidir**. Bu turda kaynak metinleri açılmadı.
