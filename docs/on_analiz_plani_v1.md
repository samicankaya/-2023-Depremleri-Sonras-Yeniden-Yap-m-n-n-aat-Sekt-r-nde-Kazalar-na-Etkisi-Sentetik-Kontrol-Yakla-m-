# Ön-analiz planı (pre-analysis plan) — v1 (DONDURULDU)

> **Durum:** **v1, 2026-12-21'de kullanıcı onayıyla dondurulmuştur**; Deprem-11'in bu plandaki kestiricilerle ilk
> etki tahmininden önce. Denetim tur 2 (`reviews/tur2_on_analiz_plani.md`, `reviews/tur2_veri_hatti.md`), tur 2b hakem
> kontrolü (`reviews/tur2b_plan_v02_hakem.md`) ve kullanıcı kararları (2026-12-21) işlenmiştir. Bu dosya değişmez:
> SHA-256 (LF satır sonlarıyla) `docs/on_analiz_plani_v1.sha256` dosyasında, git etiketi `plan-v1`. Dondurmadan sonraki
> her sapma `docs/sapmalar.md`'ye gerekçesiyle yazılır (§15). v0.1 metni git geçmişinde, commit `764b52a`.

**Başlık.** Enkazdan Sonra: 6 Şubat 2023 Depremleri Sonrası Yeniden Yapımın Ciddi İş Kazalarına Etkisi

## 0. Beyan: veriye erişim ve görülmüş sonuçlar

Bu plan veriler toplandıktan ve incelendikten **sonra** yazılmıştır; bir ön-kayıt değil, **tahmin öncesi
dondurulmuş analiz planıdır**. Planı yazanların gördüğü sonuçlar:

- **Birincil sonuç × birincil tedavi için 2024–25 statik Poisson tahminleri** tur 1 denetiminde görülmüştür:
  eğilimsiz **+0,183**, Deprem-11'e özgü doğrusal eğilimle **−0,052** (`reviews/tur1_nedensel.md` N01;
  `reviews/tur1_hakem.md` #6). Birincil sonuç (`kaza_g5p`) bu sayılar görüldükten **sonra** seçilmiştir. Bu nedenle
  A ve B kestiricilerinin işaretlerinin ayrışması büyük olasılıkla önceden bilinmektedir.
- `olum` için 2024–25 tahminleri (+0,150; kompozisyon standardize +0,009…+0,023) ve RI p'si (0,027) görülmüştür
  (`reviews/tur1_hakem.md` #7–#8).
- `kaza`, `kaza_g5p`, `olum` için ön dönem olay çalışması katsayıları ve grup ortalamaları
  (`reports/veri_kalite_raporu.md`) görülmüştür.
- Dondurma öncesi, kör kurala uyularak (yalnız donör illeri ya da yalnız 2022'ye kadarki veri) yapılan hesaplar:
  güç analizi (`reports/guc_mde.md`), Tablo 1.7 ön dönem tanısı (`reports/tani_tablo17.md`), zamanda plasebo
  (`reports/zamanda_plasebo.md`). Sonuçları §11'de.

**Dondurma anına kadar görülmemiş olanlar:** bu plandaki kestiricilerle (imputasyon A ve B, agrega SDID) Deprem-11
tahminleri; bu kestiricilerle hesaplanmış RI p-değerleri ve güven aralıkları; θ_W; ikincil sonuçların bu plandaki spesifikasyonlarla
tahminleri; heterojenlik ve sağlamlık analizleri. Okur birincil bulguyu bu bilgiyle değerlendirmelidir.

## 1. Kararlar

| Tarih | Karar | Seçim | Not |
|---|---|---|---|
| 2026-12-18 | Tedavi grubu | **Deprem-11** (`deprem11`): Adana, Adıyaman, Diyarbakır, Elazığ, Gaziantep, Hatay, Kahramanmaraş, Kilis, Malatya, Osmaniye, Şanlıurfa | Resmî OHAL-10 (CK 6785; Elazığ yok) sağlamlık |
| 2026-12-18 | Birincil sonuç | **Ciddi iş kazası** `kaza_g5p` (5+ gün iş göremezlik) | 2018 kayıt kırılması nedeniyle 2018 dışlanır |
| 2026-12-21 | Birincil sonuç yeniden düşünülsün mü? | **Hayır, `kaza_g5p` kalır** | Görülmüş sonuçlar §0'da beyan edildi; sonradan değiştirmek ek araştırmacı serbestliği olurdu |
| 2026-12-21 | SDID'in rolü | **Karar kuralı dışında, eşlik eden tahmin**; kural A ∧ B | Bu panelde SDID zaman ağırlıkları 2022'de toplanıyor (§4.3) |
| 2026-12-21 | θ_W verisi | **Dondurmadan önce çıkarıldı** | `scripts/build_sektor.py`, 36/36 kontrol |
| 2026-12-21 | Tablo 1.7 ön dönem tanısı | **Dondurmadan önce yapıldı** | §11 |
| 2026-12-18 | SGK özel veri talebi | Kullanıcı yayımlanmamış tabloları edinmeye çalışıyor | Gelirse §12; birincil hipotez değişmez |

## 2. Araştırma sorusu ve tahmin hedefleri

Deprem-11 illerinde 2024–2025 yıllarında ciddi iş kazası hızı, deprem olmasaydı gözlenecek düzeye göre ne kadar
değişti?

- **θ_T (birincil, toplam etki).** Deprem-11 illerinin **havuzlanmış** (sayı ağırlıklı) ciddi kaza sayısının
  karşı-olgusal beklenen sayıya log oranı, 2024 ve 2025 ortalaması:
  θ_k = log(Σ_{i∈D11} y_ik / Σ_{i∈D11} μ̂_ik), θ_T = (θ_2024 + θ_2025)/2; raporlanan ölçek e^θ − 1.
  Sektör bileşimindeki değişim (inşaat payının artışı) **dahildir**. Eşit il ağırlıklı sürüm yalnız sağlamlıktır.
- **θ_W (ikincil, sektör içi risk etkisi).** Aynı kestirici, offset log(sigortalı) yerine log(E_std):
  E_std_it = Σ_s S_its · λ_st, s ∈ {madencilik 05–09, imalat 10–33, inşaat 41–43, ulaştırma 49–53, diğer};
  S_its = il × sektör zorunlu sigortalı (SGK Bölüm 1, Tablo 1.11); λ_st = ulusal ciddi kaza_st / ulusal
  sigortalı_st (Bölüm 3, Tablo 3.1.1 (4a), NACE bölüm alt toplamları, 5+ = Erkek 5+ + Kadın 5+). Dosya:
  `data/processed/beklenen_std.csv` (`E_kaza_g5p_std`). θ_T − θ_W, kompozisyon kanalının **betimsel** ölçüsüdür.
  Notlar: (i) ulusal hızlar Deprem-11'i de içerir, θ_W'yi sıfıra doğru çeker; (ii) kaza tabloları 2024'ten,
  Tablo 1.11 2025'ten NACE Rev.2.1'dir; 41.10'un 68.12'ye geçişi nedeniyle inşaat λ'sı 2024'te ≈ %1 aşağı yanlı
  olabilir; (iii) 2016 kullanılmaz.
- **θ_2023 (akut faz).** A ve B'de ayrı tahmin edilir, birincil hipoteze girmez; "deprem + bildirim kesintisi"
  olarak etiketlenir, yeniden yapım etkisi sayılmaz.

## 3. Veri

- Panel: `data/processed/panel_il_yil.csv`, SHA-256 (LF)
  `d6325c2cbf0652f792782548d501625700cd5323859014f31c9822969c930d5a` (tur 2 veri hattı denetimi: 11.340 + 35 hücre
  ham kaynakla 0 fark).
- Sektör: `data/processed/sektor_ulusal_grup.csv` `fa5bc1bc…`, `il_sektor_sigortali.csv` `8311fd4f…`,
  `beklenen_std.csv` `d9677379…` (tam SHA'lar `reports/sektor_kalite.md`).
- Dönem: **ön 2017, 2019, 2020, 2021, 2022** (2018 `kaza_g5p` kırılması ve 2016 payda kırılması tahmin kodunda
  varsayılan olarak dışarıda; test `test_2018_ve_2016_varsayilan_orneklemde_yok`), **akut 2023**,
  **sonra 2024–2025**.
- Payda: `sigortali` (zorunlu 4/1-a; 2025 yıllığı Tablo 1.10 revize serisi).
- Donör havuzu (**Donör-60**): Deprem-11 ve birinci halka komşular (`komsu1`: Batman, Bingöl, Erzincan, Kayseri,
  Mardin, Mersin, Muş, Niğde, Sivas, Tunceli) dışındaki 60 il.

## 4. Kestiriciler

### 4.1 A ve B — Poisson imputasyon (birincil)

Poisson modeli (offset log `sigortali`) **yalnız tedavi görmemiş gözlemlerde** kurulur: Donör-60'ın tüm yılları ve
Deprem-11'in 2017, 2019–2022 yılları.

- **A:** il FE + yıl FE + D·1[t = k], k ∈ {2017, 2019, 2020, 2021} (karşılaştırma tabanı 2022).
- **B:** il FE + yıl FE + D·(t − 2022) (Deprem-11'e özgü doğrusal eğilim, yalnız ön dönemden).

Deprem-11'in 2023, 2024 ve 2025 gözlemleri için μ̂ tahmin edilir; θ_k ve θ_T §2'deki gibi. Böylece il etkileri ve
eğilim yalnız ön dönemden gelir ve sabit çarpımsal etki altında kestirim tam θ0 kadar kayar (kod:
`tahmin.imputasyon`, testler `test_imputasyon_*`). Havuzlanmış PPML olay çalışması (`tahmin.olay_calismasi`)
yalnız ön dönem katsayılarının grafiği ve karşılaştırma için kullanılır; iki kestirim arasındaki fark raporlanır.

### 4.2 Karar kuralı (A ∧ B)

Her biri için iki yönlü %5 RI testi ve %95 RI aralığı (§5). İşaret, nokta tahmininin işaretidir.

| Durum | Sonuç cümlesi |
|---|---|
| (1) A ve B aynı işarette, ikisinin de aralığı 0'ı dışlıyor | "Etki var (ön dönem eğilim varsayımına sağlam)" |
| (2) A ve B aynı işarette, yalnız biri 0'ı dışlıyor | "Yön tutarlı; kanıt eğilim varsayımına bağlı" — hangisinin anlamlı olduğu yazılır |
| (3) A ve B aynı işarette, hiçbiri 0'ı dışlamıyor | "Etki saptanamadı" — aralıklar ve MDE (§6) ile |
| (4) A ve B farklı işarette | "Ön dönem eğilim varsayımına bağlı, belirsiz" — B'nin aralığı ve Δ^SD bozulma değeri M* (§7) ile |

Tek bir kestirici sonradan seçilmez. Özet ve ana tabloda A ve B yan yana, her biri RI aralığı ve karar tablosu
cümlesiyle verilir; ortalama ya da birleştirilmiş tahmin verilmez. B için M* (§7) her durumda raporlanır.
Birleşik kuralın sıfır altındaki boyutu ve gücü §6'da; kural tutucudur. Aralık ile p uyuşmazsa p belirleyicidir
(kodda aralık, p testinin tam tersidir; test `test_ri_aralik_p_ile_tutarli`).
C (SDID) kuralın parçası değildir; A ile çelişirse bu ayrıca yazılır.

### 4.3 C — SDID (eşlik eden tahmin)

- Sonuç log(Σ_{i∈G} kaza_g5p / Σ_{i∈G} sigortalı · 10⁵); tedavi serisi Deprem-11 agregası (tek satır), kontroller
  tek tek Donör-60 illeri. Ön dönem 2017, 2019–2022; sonra 2024–2025; **2023 örneklemden tamamen çıkarılır**.
- ζ = (11·2)^{1/4}·σ̂; σ̂ = donörlerin ardışık gözlenen ön dönem yılları arasındaki log hız farklarının standart
  sapması (2017→2019 farkı bir kez dahil); zaman ağırlıkları için ζ_λ = 10⁻⁶·σ̂. Ağırlıklar R `synthdid`'in
  Frank–Wolfe algoritmasıyla aynı adımlarla (100 iterasyon → seyreltme → 10.000 iterasyon) bulunur
  (`tahmin.sdid`, `tahmin.sdid_agrega`; scipy SLSQP ile çapraz test).
- Raporlananlar: birim ağırlıkları (en büyükler, etkin N), zaman ağırlıkları, ağırlıklı ön dönem farkının eğilimi.
- **Bilinen sınırlılıklar:** (i) bu panelde zaman ağırlıkları fiilen 2022'de toplanır (donör plasebolarında
  λ_2022 ort. 0,97) ve birim ağırlıkları neredeyse eşittir; C, "2024–25 − 2022" ağırlıklı fark-içinde-farklara
  indirgenir ve ön dönem eğilimini düzeltmez; (ii) agrega seri, Deprem-11 illeri arasındaki istihdam kaymasına
  duyarlıdır, il sabit etkili imputasyon değildir (test `test_agrega_seri_il_ici_bilesime_duyarli_imputasyon_degil`).
- İl log hızları ortalaması üzerinden SDID yalnız sağlamlıktır.

## 5. Çıkarım

- **Randomizasyon çıkarımı (birincil).** Deprem-11 bütün plasebo hesaplarından çıkarılır. Her çekilişte
  Donör-60'tan iadesiz 11 il sahte tedavi, kalan 49 il kontrol olur; model, eğilim (B) ve SDID ağırlıkları dahil
  bütün adımlar her çekilişte yeniden uygulanır. 10.000 çekiliş, tohum `20230206`, numpy `default_rng`
  (`tahmin.plasebo_cekilisleri`). C(60,11) ≈ 3,4·10¹¹; p ≈ 0,05 civarında Monte Carlo SE ≈ 0,002.
- **p değeri:** p = min{1, 2·min[(1 + #{θ_p ≥ θ̂})/(R + 1), (1 + #{θ_p ≤ θ̂})/(R + 1)]} (asimetrik dağılıma uygun).
- **Güven aralığı:** sabit çarpımsal etki varsayımıyla (H0: Deprem-11'in 2024 ve 2025 sayıları e^{θ0} ile
  ölçeklenmiş) yukarıdaki p testi ters çevrilerek; imputasyon ve SDID'de kayma tam olduğundan kapalı biçimde
  [θ̂ − s_{(R−m)}, θ̂ − s_{(m+1)}], s sıralı plasebo, m = ⌊α(R+1)/2⌋ − 1 (R = 10.000'de 250. ve 9.751. sıra
  istatistikleri; `tahmin.ri_aralik_kayma`). "0 aralıkta" ⇔ "p > 0,05".
- **Değiştirilebilirlik uyarısı.** RI, Deprem-11 ile rastgele 11'li donör gruplarının değiştirilebilir olduğunu
  varsayar. Ana ön dönemde (2017, 2019–2022) Deprem-11'in göreli eğilimi 0,054/yıl, plasebo eğilim dağılımının
  %99,9 yüzdeliğindedir (§11). Bu yüzden
  **A'nın aralığı "paralel eğilim varsayımı altında" etiketiyle** verilir; eğilime koşullama B'nin işidir. Sonuç
  tablosunda Deprem-11'in ön dönem eğiliminin plasebo dağılımındaki yüzdeliği verilir (B modelinin eğilim
  katsayısı, ana ön dönem, birincil 10.000 çekiliş).
- Plasebo dağılımı 49 kontrolle kurulur, gerçek analiz 60 kontrolle yapılır; bu, donör-içi plasebonun bilinen bir
  farkıdır.
- **Koşullu RI (duyarlılık):** T₁₁ = Deprem-11'in 2017 ve 2019–2022 `kaza_g5p` toplamı. Birincil 10.000
  çekilişten ön dönem toplamı [0,5·T₁₁; 1,5·T₁₁] aralığında olanlar alınır (dondurma öncesi sayım 2.963); p ve
  aralık aynı formüllerle bu alt kümeden hesaplanır. A ve B için raporlanır, karar tablosunu değiştirmez.
- **Destekleyici:** havuzlanmış olay çalışmasında il kümeli sandviç SE (G/(G−1) düzeltmeli, 71 küme); 11 tedavi kümesiyle
  aşağı yanlı olduğu belirtilir. Conley–Taber uygulanmaz (RI aynı amaca hizmet eder).
- İl bazında anlamlılık testi yapılmaz; il bazında tahminler yalnız betimsel tabloda, küçültme yapılmadan verilir.

## 6. Güç (dondurma öncesi, yalnız Donör-60 plasebosu)

Sabit çarpımsal etki altında, iki yönlü α = 0,05 ve %80 güçle MDE⁺ = q_{0,975} − q_{0,20}, MDE⁻ = q_{0,80} −
q_{0,025} (`tahmin.mde`; `reports/guc_mde.md`, 10.000 çekiliş, tohum 20230206):

| Kestirici | Plasebo SD | MDE⁺ (log) | MDE⁻ (log) |
|---|---|---|---|
| A (imputasyon, taban 2022) | 0,032 | **0,092** (%9,7) | 0,086 (−%8,2) |
| B (imputasyon, doğrusal eğilim) | 0,041 | **0,106** (%11,2) | 0,122 (−%11,5) |
| **Karar kuralı A ∧ B** | — | **0,114** (%12,1) | — |
| C (SDID agrega, eşlik eden) | 0,030 | 0,083 (%8,6) | 0,084 (−%8,1) |

- A ∧ B'nin sıfır altındaki boyutu **0,0013** (iki test aynı yönde birlikte reddeder); corr(A, B) = 0,28 (plasebo).
  Güç, pozitif sabit etki τ = 0,05 / 0,08 / 0,10 / 0,12 / 0,15 için %16 / 49 / 68 / 84 / 96.
- corr(A, C) = 0,89: C, A'dan bağımsız bir kanıt değildir (§4.3).
- Havuzlanmış PPML ile imputasyon plasebo dağılımları neredeyse aynıdır (corr 1,00; en büyük fark 0,003); A ve
  B'nin v0.1 → v0.2 tanım değişikliği güç ve çıkarımı pratikte değiştirmez.
- Bu tasarım ciddi kazadaki ≈ %12'nin altındaki bir artışı karar kuralıyla güvenilir biçimde saptayamaz.

Bu MDE'ler yalnız atama ve örnekleme belirsizliğini kapsar; Deprem-11'in ön dönem eğiliminden doğabilecek
yanlılığı (A'da ≈ 0,054 × 2,5 ≈ 0,13 log) içermez. Anlamsız sonuç güven aralığıyla raporlanır.

## 7. Ön dönem eğilimine duyarlılık (Rambachan–Roth tarzı)

- **Birincil: pürüzsüzlük (Δ^SD) için basitleştirilmiş en kötü durum sınırı.** Deprem-11'in göreli eğiliminin
  (δ_t) ardışık yıllık değişiminin her yıl en çok M (log/yıl²) değişebildiği varsayılır; bu kısıt ön ve sonra
  dönemin tamamına uygulanır (ön dönem tam doğrusal kabul edilmez). B'nin θ_T'si δ'nın doğrusal bir fonksiyonudur
  ve ikinci farklara ait ağırlıkların hepsi pozitiftir; en kötü durum, her yıl +M (ya da −M) eğrilikle elde edilir.
  Ön dönem (2017, 2019–2022) en küçük kareler doğrusunun 2024–25'e dışdeğerlemesi için yanlılık sınırı
  **b(M) = 11,3·M** (δ_t = M·(t − t₀)²/2 ile doğrudan hesap; Poisson ağırlıklarıyla donörlerde 10,8–11,0, yani
  11,3 tutucudur; tur 2b H2b-01). B'nin RI aralığı her iki yönde b(M) kadar genişletilir;
  M ∈ {0; 0,005; 0,01; 0,02}; aralığın 0'ı içermeye başladığı M* raporlanır. Bu, Rambachan–Roth (2023) Δ^SD'nin
  **basitleştirilmiş bir uyarlamasıdır** (RI aralığı + en kötü durum yanlılığı; HonestDiD'in FLCI/ARP prosedürü
  değildir); makalede böyle adlandırılır.
- **Göreli büyüklük (Δ^RM)** hesaplanmaz: ön dönem ardışık farkları ≈ 0,09 olduğundan M̄ = 0,5'te bile yanlılık
  sınırı ≈ ±0,11, MDE'nin üstündedir; bu tasarımda bilgi vermeyeceği önceden belirlenmiştir (P2-10).

## 8. İkincil sonuçlar (Holm düzeltmesi, aile m = 4)

Her hipotez için Holm p'si **tek bir kestiricinin RI p-değeridir**. Kestirici, dondurmadan önce yalnız ön dönem
verisiyle yapılan eğilim tanısına göre şu kuralla seçilmiştir: Deprem-11'in ön dönem eğiliminin donör plasebo
dağılımındaki yüzdeliği %2,5–97,5 içindeyse **A**, dışındaysa **B** (tur 2b H2b-02; `reports/guc_ikincil.md`,
10.000 çekiliş). Diğer kestirici de raporlanır, Holm'a girmez. Holm birincil karar tablosundan bağımsız uygulanır;
ikinciller birincil hipotezi değiştirmez.

| # | Sonuç | Payda / offset | Yıllar | Ön dönem eğilimi (yüzdelik) | Holm p | MDE⁺ (Holm kestiricisi) |
|---|---|---|---|---|---|---|
| 1 | `olum` (ölümlü iş kazası) | log sigortalı | 2017–2025 (**2018 dahil**) | 0,007 (%50,9) | **A** | 0,309 |
| 2 | `kaza` (tüm kazalar) | log sigortalı | §3 (2018 hariç) | 0,057 (%100) | **B** | 0,144 |
| 3 | `gig_gun` (geçici iş göremezlik günü) | log `kaza` | §3 (2018 hariç) | −0,023 (%1,0) | **B** | 0,159 |
| 4 | θ_W (`kaza_g5p`) | log E_std (§2) | §3 (2018 hariç) | 0,047 (%99,7) | **B** | 0,104 |

- `olum`'da C uygulanmaz (sıfır sayımlar). Ölüm için güç düşüktür (MDE⁺ ≈ %36).
- `gig_gun` sonuçtan etkilenen bir paydaya (`kaza`) koşullu olduğundan **betimsel** yorumlanır.
- `kaza` bildirim değişimine duyarlıdır.

## 9. Heterojenlik (önceden belirlenmiş, keşifsel)

- Hasar katmanları (tur 1 N07 doğal kırılımı, sabit): **Ağır-4** Hatay, Kahramanmaraş, Adıyaman, Malatya;
  **Orta-4** Osmaniye, Elazığ, Kilis, Gaziantep; **Hafif-3** Diyarbakır, Şanlıurfa, Adana. Her katman için A ve B;
  Ağır-4 RI'sı C(60,4) = 487.635 atamanın tamamıyla. Ağır-4 MDE'si ≈ 0,14–0,20 log (tur 2 denetimi).
- Sürekli doz `kura_konut_1000`: yalnız keşifsel; doz ile inşaat payı ve sigortalı değişimi güçlü ilişkili
  (ρ_s ≈ 0,84–0,93), nedensel doz-yanıt iddiası kurulmaz.

## 10. Önceden belirlenmiş sağlamlık analizleri (A ve B)

Her analizde RI aynı kuralla yeniden kurulur: havuz = o analizin donör havuzu, çekilen il sayısı = o analizin
tedavi il sayısı, 10.000 çekiliş, tohum 20230206; atama sayısı ≤ 500.000 ise tam sayım (Ağır-4, Orta-4: C(60,4);
Hafif-3: C(60,3)). Yıl kümesi aksi yazılmadıkça §3'teki gibidir; 2018, şiddete bağlı sonuçlarda (`kaza_g*`,
`gig_gun`) kod tarafından engellenir (`izin_2018`).

1. Tedavi = **OHAL-10** (Elazığ hariç; Elazığ donöre de alınmaz).
2. Leave-one-out: her Deprem-11 ili sırayla çıkarılır; Hatay ve Elazığ (2020 Sivrice) ayrıca adlandırılır. Uç
   değerler silinmez, kırpılmaz.
3. Payda: aktif 4/1-a (zorunlu + stajyer-kursiyer + çırak; Tablo 1.7), ön dönem 2019–2022.
4. 2025 hariç (θ = θ_2024). θ_W için gerekçe Tablo 1.11'in 2025'te NACE Rev.2.1'e geçmesi; θ_T için yalnız tek
   yıla duyarlılık (il kaza tablosu ve zorunlu sigortalı NACE'ye bağlı değildir).
5. Donör: komşular dahil; 2023 göç şoku en büyük 10 il hariç; İstanbul hariç; donör leave-one-out.
6. 2016 dahil (revize payda ile) ön dönem.
7. Eşit il ağırlıklı kestirim hedefi: il log hızları ortalaması üzerinden SDID ve il başına θ'ların ortalaması.
8. Taban ön dönem ortalaması (A0, `tahmin.imputasyon(model="A0")`).
9. θ_W için beş sektör grubu yerine inşaat / diğer ikilisi.
- **Farklı kestirim hedefi (sağlamlık sayılmaz):** sabit 2022 paydası ve nüfus paydası, hız değil sayım/yük
  değişimini ölçer; yeniden yapımın istihdam artışını etkiye katar. Ayrı etiketle raporlanır.

## 11. Dondurma öncesi tanılar (kör)

**11.1 Payda kapsamı (Tablo 1.7; `reports/tani_tablo17.md`; yalnız 2019–2022).** Stajyer + çırak / zorunlu
sigortalı oranı Deprem-11'de %12,8 → %21,4, Donör-60'ta %9,3 → %10,7 (2019 → 2022). Deprem-11'e özgü doğrusal
eğilim (Poisson FE, yıl başına log), donör plasebo dağılımındaki yüzdeliğiyle (10.000 çekiliş):

| Sonuç | Payda: zorunlu | Payda: zorunlu + stajyer + çırak |
|---|---|---|
| `kaza_g5p` | 0,057 (%99,2; z 2,34) | 0,042 (%93,5; z 1,62) |
| `kaza` | 0,059 (%100; z 2,25) | 0,042 (%99,5; z 1,74) |
| `olum` | 0,011 (%65; z 0,18) | −0,006 (%52; z −0,07) |

Ana ön dönemde (2017, 2019–2022; zorunlu payda) `kaza_g5p` eğilimi **0,054/yıl, %99,9 yüzdelik** (3.000
çekiliş; tur 2'de ve tur 2b'de bağımsız olarak aynı).

Okuma: kazaların bu grupları tamamen içerdiği varsayımı altında, `kaza_g5p` ön dönem eğiliminin en çok ≈ dörtte
biri payda kapsamından gelebilir; eğilim ortadan kalkmaz. Ölümde ön dönem eğilimi yoktur. Bu, A'nın paralel
eğilim varsayımının `kaza_g5p` için zayıf, B'nin eğilim düzeltmesinin gerekli olduğunu destekler.

**11.2 Zamanda plasebo (`reports/zamanda_plasebo.md`; yalnız 2017–2022).** Sahte tedavi 2021; sahte ön dönem
2017, 2019, 2020 (taban 2020); sahte sonra 2021–2022:

| Kestirici | Deprem-11 sahte θ | Yüzdelik | RI p | %95 RI aralığı |
|---|---|---|---|---|
| A | +0,052 | %81,7 | 0,37 | [−0,048; 0,135] |
| B (3 ön dönem noktası; betimsel) | −0,022 | %36,4 | 0,73 | [−0,138; 0,082] |
| C (2.000 çekiliş) | +0,105 | %91,5 | 0,17 | [−0,029; 0,144] |

Okuma: hiçbiri %5 düzeyinde anlamlı değildir; ancak A ve C, ön dönem eğilimini beklenen yönde ve büyüklükte
(≈ 0,05/yıl × 1,5 yıl) taşır, B taşımaz. Asıl analizde 2024–25, 2022'den 2,5 yıl uzakta olduğundan A'daki olası
eğilim yanlılığı (≈ 0,13) bu plasebodakinden büyüktür.

Bu tanılar yorumda kullanılır; karar kuralını (§4.2) değiştirmez.

## 12. SGK'dan ek veri gelirse

- **İl × ay:** 2023'ü Şubat (akut) ve Mart–Aralık olarak ayırıp 2023 sonrası aylarını sonuç dönemine eklemek.
- **İl × sektör kaza:** inşaat sektörü ciddi kaza hızı ayrı sonuç olarak (başlıktaki "inşaat" iddiası doğrudan).
- Bu analizler **ek** olarak raporlanır, birincil hipotezi değiştirmez.

## 13. Bilinen sınırlılıklar

- İl × sektör kaza verisi yayımlanmadığı için inşaat kanalı yalnız θ_T − θ_W ile dolaylı ölçülür.
- 2023 EYT düzenlemesi sigortalı paydasını iller arasında farklı oranda düşürdü (donörlerde 2022→23 Δlog medyanı
  −0,061); Deprem-11'de bu, deprem kaynaklı iş kaybından ayrıştırılamaz.
- `kaza_g5p` ön dönem eğilimi (§5, §11); 2018 kayıt kırılması.
- Pay (kaza) stajyer/çırak içerebilir, payda (zorunlu) içermez (SGK'dan doğrulanamadı; §11 tanısı).
- RI değiştirilebilirliği ön dönemde sağlanmıyor (§5); A'nın aralığı koşulludur.
- C bu panelde bağımsız bir kanıt değildir (§4.3).

## 14. Yazılım ve tekrarlanabilirlik

- Python 3.12.6; sürümler `requirements.txt` (sabit) ve `requirements.lock` (tam `pip freeze`).
- Kod: `src/deprem_isg/tahmin.py`, `src/deprem_isg/sektor.py`; betikler `scripts/plasebo_guc.py`,
  `scripts/tani_tablo17.py`, `scripts/zamanda_plasebo.py`, `scripts/build_sektor.py`. Testler `tests/test_tahmin.py`,
  `tests/test_sektor.py` (statsmodels ve scipy ile bağımsız çapraz kontroller dahil).
- İkincil güç/tanı betiği `scripts/plasebo_ikincil.py` (§8).
- Dondurma öncesi donör plasebo dağılımları (`data/interim/plasebo/`, depoya girmez; betiklerle yeniden üretilir,
  aynı çekilişler ve tohumla birebir aynı çıkmalıdır). SHA-256:
  - `A0_imp.npy`: `ed8565f3713d4501dcaaf8c938dbdbeecef8cb9bcab1296c7be3fee06db14fab`
  - `A_havuz.npy`: `511f163b334204ffcf0c8bc6d7c4dc24adcfa889c3018a61a1d0066a160a193a`
  - `A_imp.npy`: `82ffd690d85cfc517e284c7575fd892d6fc74f060afc2c73691ed920cc1ab8cd`
  - `B_havuz.npy`: `98216ab46985b30da02210ed191687d7a4925395283846d385a283c017bb0f57`
  - `B_imp.npy`: `1e0c0bdbed62565fe0ae33574059c39502506c007d52bd85b50a3ef978a6c47b`
  - `C_agrega.npy`: `19535da81d3b09de7362f280221fd6662c7c9d863d9d47d74e3c05f4b1860d8e`
  - `C_ilort.npy`: `ebbd29b4204f633b26644b631b02658dfe803471d096dc2ca69926b75442593b`
  - `cekilisler.npy`: `868bbad9966d916997638b09b7e515ef457d17c8c0c07d5d01d0320ca56771af`
  - `ik_giggun_A.npy`: `f11001ab8a200e84284eaddb29e17eec8949b9728fa90e39d9df77e5a3fefb29`
  - `ik_giggun_B.npy`: `844547f06ba5d0aec511accaf0fa80b012635aa27acb138bd9b8c7b2d03964c3`
  - `ik_kaza_A.npy`: `5c5e6b544c258ee4ba476d2010f772c93c24b0d92f2cf944173d51e080cb5233`
  - `ik_kaza_B.npy`: `f93af58fc117f35ee1836ecac266bb142adc5faa771c85ece0dfedcbaac95704`
  - `ik_olum_A.npy`: `227f4c00d0fd758c222033aece62e7152db29d5c238901248cef6470b8fc434e`
  - `ik_thetaW_A.npy`: `207e58b1e64ecfe713daa9c80002a2633af72735221856cf17f9f6cbbb774bdd`
  - `ik_thetaW_B.npy`: `24e1c2ffe5b38faf156b8506c9d4802b8de05907c409f3649367549539622536`
- Dondurulan kod durumu: `plan-v1` etiketinin gösterdiği commit.
- Birincil tahmin betiği (`scripts/tahmin.py`) dondurmadan sonra yazılır; `docs/on_analiz_plani_v1.md` yoksa ya da
  SHA'sı `docs/on_analiz_plani_v1.sha256` ile uyuşmazsa ya da yukarıdaki plasebo SHA'larından biri tutmazsa
  çalışmayı reddeder.

## 15. Sapmalar

Dondurmadan sonraki sapmalar bu dosyaya değil, `docs/sapmalar.md`'ye tarih, gerekçe ve etkisiyle yazılır.

## 16. Değişiklik kaydı

### v0.3 → v1 (dondurma, 2026-12-21)

- Yalnız durum başlığı, §14 son maddesi ve §15 yönlendirmesi; yöntem değişikliği yok.

### v0.2 → v0.3 (tur 2b hakem kontrolü, `reviews/tur2b_plan_v02_hakem.md`)

- §7 Δ^SD sınırı b(M) = 4,5·M → **11,3·M** (ön dönem tam doğrusal varsayımı kaldırıldı); M ızgarası
  {0; 0,005; 0,01; 0,02} (H2b-01).
- §8 Holm: kestirici, ön dönem eğilim yüzdeliğine göre önceden seçilir; `kaza`, `gig_gun` ve θ_W için B, `olum` için
  A; ikincil güç ve tanı `reports/guc_ikincil.md` (H2b-02).
- RI aralığı sıra istatistikleriyle, p testinin tam tersi; kod düzeltildi ve test eklendi (H2b-03).
- Koşullu RI kuralı sabitlendi (2.963 çekiliş) (H2b-04); sağlamlık analizlerinde RI ve yıl kümesi kuralı, 2018 kod
  koruması (H2b-05, H2b-08); §10.4 gerekçesi (H2b-06); ana ön dönem yüzdeliği %99,9 (H2b-07); özette A ve B yan
  yana, M* her durumda (H2b-09); kod ve plasebo SHA'ları §14 (H2b-10); küçük metin düzeltmeleri (H2b-11).

### v0.1 → v0.2

- §0: tur 1'de görülen `kaza_g5p` 2024–25 tahminleri beyan edildi (P2-01).
- A ve B havuzlanmış PPML yerine Poisson imputasyon; A'nın tabanı 2022'de tutuldu (P2-05).
- Karar kuralı A ∧ B, dört durumlu tablo; C kuraldan çıkarıldı (P2-03, kullanıcı kararı).
- C: agrega tedavi serisi, 2023 dışarıda, ζ tanımı, sınırlılıklar (P2-06).
- RI: Deprem-11 plasebolardan çıkarılır; asimetrik p; kapalı biçimli aralık; değiştirilebilirlik uyarısı ve koşullu
  RI (P2-02, P2-04). Conley–Taber çıkarıldı.
- Güç: MDE tanımı ve sayılar (P2-08).
- Rambachan–Roth: Δ^SD basitleştirilmiş sınır birincil, Δ^RM hesaplanmaz (P2-10).
- Holm: hipotez başına A'nın RI p'si; `olum`'da C yok; `gig_gun` betimsel (P2-07).
- θ_W: beş sektör grubu, veri çıkarıldı (P2-09, H-06).
- Heterojenlik katmanları sabitlendi; il bazında küçültme kaldırıldı (P2-13).
- Sağlamlık: aktif 4/1-a paydası somutlaştı; sabit 2022 ve nüfus paydası "farklı hedef" etiketi (P2-11).
- Kestirim hedefinin ağırlığı (havuzlanmış, sayı ağırlıklı) açıkça yazıldı (P2-12).
- Başlıktaki yöntem alt başlığı çıkarıldı (SDID artık karar kuralı dışında).
