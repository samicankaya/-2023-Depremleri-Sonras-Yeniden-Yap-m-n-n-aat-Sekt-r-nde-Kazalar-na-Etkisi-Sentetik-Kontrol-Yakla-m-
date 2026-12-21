# Denetim tur 3b — Heterojenlik (§9) ve sağlamlık (§10) sonuç denetimi

**Denetlenen:** `reports/sonuc_saglamlik.md` ve `.json` (commit `b4a8054`), `scripts/saglamlik.py` (commit `d9bef82`,
hızlı yol eklentisi `5bbd8fd`), `src/deprem_isg/hizli.py`, `tests/test_hizli.py`, plasebo önbelleği
`data/interim/saglamlik/*.npy` (146 dosya), `docs/sapmalar.md` #1–#6; dondurulmuş plan `docs/on_analiz_plani_v1.md`
(etiket `plan-v1`).

**Yöntem:** Bütün nokta tahminleri, depo dışında geçici bir klasörde yazılmış bağımsız kodla yeniden hesaplandı:
yoğun tasarımlı, elle yazılmış bir Poisson Newton çözücüsü (il FE + yıl FE + A: D×1[t=k], k < 2022 / B: D×(t−2022) /
A0; offset log payda; yalnız tedavi görmemiş hücreler) ve üç nokta için ayrıca statsmodels GLM Poisson.
`tahmin.py` ve `hizli.py` yeniden hesapta çağrılmadı; `hizli.py` yalnız 3. görevde sınanan nesne olarak çağrıldı.
Tablo 1.7 için `sektor.parse_tablo17` kullanıldı (görev izin veriyor), birleşim ve aktif paydası denetçi kodunda.
İnşaat/diğer beklenen sayısı (`E2`) `il_sektor_sigortali.csv` + `sektor_ulusal_grup.csv`'den bağımsız kuruldu;
aynı kod beş grupla `beklenen_std.csv`'yi 729 hücrede 2·10⁻¹⁶ göreli farkla yeniden üretti (yapı kontrolü).
Plasebo çekilişleri plan §5 kuralıyla (numpy `default_rng(20230206)`, sıralı havuzdan iadesiz `choice`, her çekiliş
sıralı) denetçi kodunda yeniden üretildi; tam sayımda sözlük sırasındaki k'ıncı kombinasyon doğrudan hesaplandı.
p ve aralık plan §5 formüllerinden yazıldı. Paralel süreç kullanılmadı (en çok 3 eşzamanlı tek süreçli iş).
Depoda bu rapor dışında hiçbir dosya değiştirilmedi.

## Hüküm: **DOĞRULANDI** (sayısal fark yok) — bir plan maddesi eksik (P1), P0 yok

- Raporlanan 61 nokta tahmininin hepsi (3 katman × A/B, 11 tedavi LOO × A/B, §10.1, 3, 4, 5a–c, 6, 8, 9, iki farklı
  hedef, eşit ağırlıklı Aort/Bort ve 5 donör LOO) bağımsız olarak üretildi; **en büyük mutlak fark 4,7·10⁻¹⁴**.
- 22 plasebo dağılımının alt kümesi (150–300 çekiliş ya da tam sayımda 200–300 rastgele indeks) sıfırdan yeniden
  kuruldu; çekilişler ve sıralama birebir. Düzeltilmiş denetçi çözücüsüyle kurulan 11 dağılımda fark **≤ 2·10⁻¹³**;
  ilk turda kurulan 11'inde ≤ 4·10⁻⁹ — bu, denetçi çözücüsünün durma kuralından kaynaklandı (§1.2 dipnot ¹), hiçbir
  p'yi değiştirmez.
- Önbellekteki 146 dağılımın hepsinden p, aralık ve karar durumu plan formülleriyle yeniden hesaplandı: JSON ile
  **fark 0**, uzunluklar (10.000 / 34.220 / 487.635) ve sonluluk tamam, 86 analizin 86'sında durum aynı.
- Hızlı yol (`hizli.imputasyon_hizli`), test kapsamı dışındaki 1.246 durumda (5 illik havuz, 1 ya da 4 tedavi ile
  tek kontrol, 59/60 tedavi, aktif/nüfus/sabit 2022/E2 paydaları, 2016 dahil, 2025 hariç, 2023'süz, sıfır sayımlı
  `olum`) denetçi çözücüsüyle **≤ 8·10⁻¹⁴** farkla aynı.
- **Eksik:** plan §10.4'ün θ_W kolu (2025 hariç θ_W) yok (S3b-01, P1). Denetçi hesabı §1.4'te.
- **Yorum riskleri:** aktif paydalı A'nın p = 0,0014'ü ve farklı hedeflerdeki "durum 2", ön dönem eğilimi ve payda
  patikası bilinmeden okunursa yanıltır (S3b-04, S3b-05; P1 yorum). Bütün sağlamlık sürümleri birincil kararı
  (durum 4) değiştirmiyor.

## 1. Yeniden hesap tablosu

### 1.1 Nokta tahminleri (θ_T, log; rapor = `sonuc_saglamlik.json`)

| Analiz | A rapor | A denetçi | B rapor | B denetçi | |fark| en çok |
|---|---|---|---|---|---|
| Ağır-4 (Hatay, K.Maraş, Adıyaman, Malatya) | +0,004439 | +0,004439 | −0,068045 | −0,068045 | < 10⁻¹³ |
| Orta-4 (Osmaniye, Elazığ, Kilis, Gaziantep) | +0,114977 | +0,114977 | −0,064845 | −0,064845 | < 10⁻¹³ |
| Hafif-3 (Diyarbakır, Şanlıurfa, Adana) | +0,076121 | +0,076121 | −0,024260 | −0,024260 | < 10⁻¹³ |
| §10.1 OHAL-10 | +0,065686 | +0,065686 | −0,066158 | −0,066158 | < 10⁻¹³ |
| §10.3 payda aktif (2019–2022 ön dönem) | +0,098247 | +0,098247 | −0,002710 | −0,002710 | < 10⁻¹³ |
| §10.4 2025 hariç (θ_2024) | +0,043301 | +0,043301 | −0,053036 | −0,053036 | < 10⁻¹³ |
| §10.5a komşular dahil (70) | +0,064004 | +0,064004 | −0,063499 | −0,063499 | < 10⁻¹³ |
| §10.5b göç şoku 10 il hariç (50) | +0,069056 | +0,069056 | −0,053250 | −0,053250 | < 10⁻¹³ |
| §10.5c İstanbul hariç (59) | +0,069293 | +0,069293 | −0,045863 | −0,045863 | < 10⁻¹³ |
| §10.5d donör LOO: Ankara / İzmir / Bursa / Antalya | +0,0727 / +0,0623 / +0,0690 / +0,0724 | aynı | −0,0512 / −0,0613 / −0,0492 / −0,0536 | aynı | < 10⁻¹³ |
| §10.6 2016 dahil | +0,067641 | +0,067641 | −0,037508 | −0,037508 | < 10⁻¹³ |
| §10.7 eşit il ağırlıklı (Aort / Bort) | +0,077847 | +0,077847 | −0,045392 | −0,045392 | < 10⁻¹³ |
| §10.8 A0 | +0,181385 | +0,181385 | — | — | < 10⁻¹³ |
| §10.9 θ_W inşaat/diğer | +0,078125 | +0,078125 | −0,044109 | −0,044109 | < 10⁻¹³ |
| Farklı hedef: sabit 2022 | +0,170449 | +0,170449 | +0,013765 | +0,013765 | < 10⁻¹³ |
| Farklı hedef: nüfus | +0,187208 | +0,187208 | +0,025459 | +0,025459 | < 10⁻¹³ |
| §10.2 LOO (11 il × A/B) | +0,0333 (Gaziantep) … +0,0835 (Malatya) | aynı | −0,0694 (Diyarbakır) … −0,0381 (K.Maraş) | aynı | < 10⁻¹³ |

statsmodels GLM çapraz kontrolü: Ağır-4 A +0,0044393, Orta-4 A +0,1149771, aktif B −0,0027103 (aynı).
Tanım kontrolleri: OHAL-10 = Deprem-11 − Elazığ (panel `ohal10` sütunuyla aynı); Tablo 1.7 zorunlu = panel
`sigortali` (2019–2025, 567 hücre, fark 0); göç şoku listesi denetçi kodunda aynı 10 il (10. il 25,6‰, 11. il
23,6‰ — sınırda bağ yok); il bazında θ_i tablosu (A ve B, 11 il) aynı.

### 1.2 Plasebo dağılımları (alt küme yeniden kurulumu)

| Analiz / model | Havuz, n | Atama | Yeniden kurulan | En büyük |fark| | p rapor = denetçi | aralık rapor = denetçi |
|---|---|---|---|---|---|---|
| OHAL-10 (= 11 tedavi LOO'nun ortak dağılımı) A / B | 60, 10 | 10.000 | ilk 300 / 300 | ≤ 4·10⁻⁹ ¹ | 0,0620 / 0,2028 | [−0,0028; +0,1234] / [−0,1307; +0,0302] |
| Payda aktif A / B | 60, 11 | 10.000 | 300 / 300 | ≤ 4·10⁻⁹ ¹ | 0,0014 / 0,9463 | [+0,0317; +0,1530] / [−0,1079; +0,1110] |
| 2016 dahil A / B | 60, 11 | 10.000 | 300 / 300 | ≤ 4·10⁻⁹ ¹ | 0,0426 / 0,4880 | aynı |
| 2025 hariç A / B | 60, 11 | 10.000 | 150 / 300 | 3·10⁻¹⁴ / 1·10⁻⁹ ¹ | 0,2308 / 0,1884 | aynı |
| Göç10 hariç A | 50, 11 | 10.000 | 300 | ≤ 2·10⁻⁹ ¹ | 0,0212 | aynı |
| Komşular dahil B | 70, 11 | 10.000 | 150 | 2·10⁻¹⁰ ¹ | 0,1916 | aynı |
| İstanbul hariç (= donör LOO İstanbul) B | 59, 11 | 10.000 | 150 | 1·10⁻¹⁵ | 0,3566 | aynı |
| Donör LOO Ankara A / B | 59, 11 | 10.000 | 300 / 300 | ≤ 1,5·10⁻⁹ ¹ | 0,0426 / 0,3394 | aynı |
| θ_W inşaat/diğer B | 60, 11 | 10.000 | 150 | 2·10⁻¹⁵ | 0,3662 | aynı |
| Sabit 2022 A; nüfus B | 60, 11 | 10.000 | 150; 150 | ≤ 2·10⁻¹⁵ | 0,0002; 0,6425 | aynı |
| Eşit ağırlık Aort / Bort | 60, 11 | 10.000 | 150 / 150 | ≤ 2·10⁻¹³ | 0,0540 / 0,9093 | aynı |
| A0 | 60, 11 | 10.000 | 150 | 2·10⁻¹⁴ | 0,0016 | [+0,0542; +0,2788] |
| **Ağır-4 / Orta-4 A, B (tam sayım)** | 60, 4 | **487.635 = C(60,4)** | 300 rastgele indeks × 2 | ≤ 3·10⁻¹⁵ | A 0,9745, B 0,3634 | aynı |
| **Hafif-3 A (tam sayım)** | 60, 3 | **34.220 = C(60,3)** | 200 rastgele indeks | 2·10⁻¹⁵ | 0,2174 | aynı |

¹ İlk turda denetçi çözücüsünün durma kuralı (adım yarılamada erken çıkış) bazı fitlerde ≈ 10⁻⁸ düzeyinde erken
duruyordu; aynı durumlar `tahmin.imputasyon`, `hizli` ve statsmodels'te 10 hanede aynıydı, yani sapma denetçi
kodundaydı. Düzeltilmiş çözücüyle sonraki satırlarda fark ≤ 2·10⁻¹³; işaretli satırlar zaten ≤ 4·10⁻⁹ idi ve hiçbir
p'yi değiştirmez.

**Tam sayım kontrolü:** önbellek uzunluğu 487.635 ve 34.220; rastgele seçilen indekslerde denetçinin sözlük sırasıyla
ürettiği kombinasyonun θ'sı önbellekteki değere eşit → atama kümesi `itertools.combinations(sıralı Donör-60, n)`
ve sıralaması doğrulandı. Ağır-4 ve Orta-4 aynı dağılımı paylaşıyor (aynı havuz ve n; doğru). Tam sayımda gerçek
atama havuzda olmadığından (1 + #)/(R + 1) formülü bir "ek" atama sayar; bu tutucu ve plana uygun.

**Önbelleğin tamamı:** 146 dosyanın her biri bir analiz × modele eşleniyor (yetim dosya yok); 86 analizin 86'sında
p, aralık ve durum JSON ile birebir. Paylaşılan dağılımlar plana uygun: OHAL-10 ile 11 tedavi LOO'su (60 havuz,
10 çekilir), İstanbul hariç ile donör LOO İstanbul (59, 11). İl ortalamalı SDID (`Cil`) dağılımı bağımsız
yeniden kurulmadı (yalnız p/aralık önbellekten doğrulandı).

### 1.3 Hızlı yolun doğruluğu (görev 3)

`hizli.imputasyon_hizli` ile denetçi çözücüsü, gerçek veride 9 spesifikasyon (ana; aktif 2019–2025; 2016 dahil;
2025 hariç; sabit 2022; nüfus; E2; 2016 dahil + 2025 hariç; 2023'süz yıl kümesi) × 10 havuz/tedavi düzeni (5 il/1
tedavi, 5/4 — tek kontrol il, 8/3, 12/6, 60/1, 60/3, 60/4, 60/11, 60/30, 60/59) × 6 rastgele çekiliş × A/B ve
gerçek tedavi grupları (Deprem-11, üç katman, OHAL-10, yalnız Gaziantep, yalnız Kilis) üzerinde karşılaştırıldı
(1.206 durum) ve ayrıca sıfır sayımlı hücreler içeren `olum` için 40 durum: **en büyük fark 8·10⁻¹⁴**. Hiçbir
durumda yakınsama hatası yok. Hızlı yol, kapsadığı modelde (A, B) sayısal olarak referansa eşdeğerdir.

### 1.4 Eksik §10.4 θ_W kolu — denetçi hesabı (S3b-01)

θ_W (offset log `E_kaza_g5p_std`, beş grup), yıllar 2017, 2019–2024, θ = θ_2024; RI Donör-60, 11 il, 10.000 çekiliş,
tohum 20230206 (denetçi kodu; kontrol olarak aynı kodla 2024–25 θ_W birincil rapordaki A +0,045 / B −0,056'yı verir):

| Kestirici | θ (θ_2024) | %95 RI aralığı | p | Not |
|---|---|---|---|---|
| A | +0,016 | [−0,039; +0,068] | 0,6207 | |
| B (Holm kestiricisi) | −0,062 | [−0,119; +0,013] | 0,1174 | durum 4 (farklı işaret) |

2025'i dışarıda bırakmak θ_W'nin karar durumunu değiştirmiyor (2024–25: A +0,045 p 0,11, B −0,056 p 0,25): B
neredeyse aynı, A +0,045'ten +0,016'ya iniyor ve anlamsız kalıyor. Bu, 2025 NACE Rev.2.1 geçişinin θ_W sonucunu
belirlemediğiyle tutarlıdır (tek yıllık kestirimin gücü daha düşük olduğundan kanıt değil).

Bu bir denetçi hesabıdır; resmî sonuç betikle üretilip rapora eklenmelidir (plan içi analiz, sapma değil).

## 2. Plana uygunluk (§9, §10) ve RI kuralı

| Plan maddesi | Uygulama | Havuz / n / atama | Hüküm |
|---|---|---|---|
| §9 Ağır-4, Orta-4, Hafif-3, A ve B | var; diğer Deprem-11 illeri örneklemden çıkarılmış, katmana özgü D×yıl / eğilim | 60 / 4 / tam 487.635; 60 / 3 / tam 34.220 | uygun |
| §9 Ağır-4 MDE ≈ 0,14–0,20 | raporda yok | — | P2 (S3b-07): denetçi: Ağır-4 A MDE⁺ 0,145, B 0,195; Hafif-3 A 0,168, B 0,255 |
| §9 sürekli doz (keşifsel) | Spearman ρ θ_i ~ doz | — | uygun; S3b-08 |
| §10.1 OHAL-10, Elazığ donöre de alınmaz | var | 60 / 10 / 10.000 | uygun |
| §10.2 tedavi LOO (11), uç değer silinmez | var; çıkarılan il örneklemden tamamen çıkıyor | 60 / 10 / 10.000 | uygun (LOO Elazığ ≡ OHAL-10, beklenen) |
| §10.3 aktif 4/1-a, ön dönem 2019–2022 | var | 60 / 11 / 10.000 | uygun; yorum S3b-04 |
| §10.4 2025 hariç — θ_T | var | 60 / 11 / 10.000 | uygun |
| §10.4 2025 hariç — **θ_W** | **yok** | — | **P1 (S3b-01)** |
| §10.5a komşular dahil | var | 70 / 11 / 10.000 | uygun |
| §10.5b göç şoku 10 il hariç | var (sapma #1 tanımı) | 50 / 11 / 10.000 | uygun; S3b-06 |
| §10.5c İstanbul hariç | var | 59 / 11 / 10.000 | uygun |
| §10.5d donör LOO | var (sapma #2) | 59 / 11 / 10.000 × 60 | uygun |
| §10.6 2016 dahil (revize payda) | var | 60 / 11 / 10.000 | uygun |
| §10.7 eşit il ağırlıklı (θ_i ort., il ortalamalı SDID) | var (Aort, Bort, Cil) | 60 / 11 / 10.000 | uygun; S3b-09 |
| §10.8 A0 | var | 60 / 11 / 10.000 | uygun |
| §10.9 θ_W inşaat/diğer | var (A ve B) | 60 / 11 / 10.000 | uygun |
| Farklı hedef: sabit 2022, nüfus | var, ayrı etiket | 60 / 11 / 10.000 | uygun; yorum S3b-05 |
| §10 2018 koruması | `_yil_korumasi` hem referans hem `hizli.Panel`'de | — | uygun |

**RI kuralı:** her analizde havuz = o analizin donör havuzu, n = tedavi il sayısı, 10.000 çekiliş, tohum 20230206;
C(havuz, n) ≤ 500.000 ise tam sayım. Kod (`atamalar`) bunu uyguluyor; denetçinin bağımsız çekilişleri önbellekle
birebir aynı (§1.2). Plasebo hesapları yalnız havuz illerinin verisiyle yapılıyor.

**Sapma #1 ve #2 zaman sırası (git + önbellek değiştirme zamanları):**

| Zaman (2026-12-21/22, +03) | Olay |
|---|---|
| 22:42 | `62c8999` birincil sonuçlar |
| 22:58 – 23:34 | Önbelleğe yazılan ilk sağlamlık dağılımları: §10.7 Aort, Bort, Cil ve §10.8 A0 (commit edilmemiş betik sürümüyle) |
| **23:17** | **`05a1d46` — sapma #1 (göç şoku tanımı) ve #2 (donör LOO RI) `docs/sapmalar.md`'ye girdi** |
| 23:35 | `d9bef82` `scripts/saglamlik.py` (göç10 tanımı kodda) |
| 23:37 – 23:57 | OHAL-10/LOO, aktif, 2025 hariç, komşular (hızlı yol commit'inden önce; commit edilmiş `d9bef82` sürümünde plasebo referans yolla hesaplanır) |
| 23:57 | `5bbd8fd` hızlı yol, sapma #6 |
| **23:58** | **göç10 hariç dağılımı**; 23:58 – 00:34 donör LOO (60), 00:01 – 00:15 katmanlar |
| 00:35 | `b4a8054` sonuç raporu |

Kanıt, #1 ve #2'nin ilgili sağlamlık sonuçlarından **önce** sabitlendiği iddiasıyla tutarlı (göç10 ve donör LOO
dağılımları commit'ten 40 dk sonra). Önbelleğe yazılmayan deneme koşuları bu yolla görülemez; "kanıt" değil
"tutarlılık" denmeli. #1/#2 commit'inden önce yalnız §10.7–§10.8 hesaplanmıştı; bunlar planda tam tanımlı, sapma
içermez. Sapmalar içerik olarak makul: #2 plan §10 RI kuralının doğrudan uygulaması; #1 için S3b-06.

## 2b. Bulgular

| ID | Önem | Bulgu | Öneri |
|---|---|---|---|
| S3b-01 | **P1** | **Plan §10.4'ün θ_W kolu yok.** Plan maddesi gerekçeyi açıkça θ_W için yazıyor ("θ_W için gerekçe Tablo 1.11'in 2025'te NACE Rev.2.1'e geçmesi; θ_T için yalnız tek yıla duyarlılık"); betik yalnız θ_T'yi koşuyor. Denetçi hesabı §1.4. | Betiğe `payda="E_kaza_g5p_std"`, `yillar=ON+(2023, 2024)`, `sonra=(2024,)` analizi eklensin (A ve B; B Holm kestiricisi), rapora "§10.4 θ_W" satırı. Plan içi; sapma kaydı gerekmez, ama `sapmalar.md`'ye "ilk raporda eksikti, eklendi" notu (#4 gibi). |
| S3b-02 | P2 | **Plasebo önbellek anahtarı kod ve veri sürümünü içermiyor** (`plasebo_anahtari`: veri adı, havuz, n, sonuç, payda, yıllar, model). §10.7–§10.8 dağılımları (22:58–23:34) betiğin commit edilmiş hâlinden önce üretildi; panel ya da tahminci değişirse eski dağılım sessizce kullanılır. Örneklediğim bütün dağılımlar (Aort, Bort, A0 dahil) güncel kodla aynı; `Cil` bağımsız sınanmadı. | Anahtara panel SHA'sı ve `tahmin.py`/`hizli.py` karması eklensin ya da son üretimden önce önbellek silinip temiz commit'ten yeniden koşulsun; en azından rapora önbellek manifesti (dosya → analiz → SHA) yazılsın. |
| S3b-03 | P2 | **Sapma #6 metni kodla tam örtüşmüyor:** "her analiz başında 20 atamada < 1e-9 sınanır" — kod yalnız önbellek yoksa sınıyor; `5bbd8fd`'den önce üretilen dağılımlar (OHAL-10/LOO, aktif, 2025 hariç, komşular) hızlı yol commit'inden önce üretildi; commit edilmiş `d9bef82` sürümünde plasebo referans yolla hesaplanır, dolayısıyla bunlarda karşılaştırma yapılmadı. Sayısal sonuç etkilenmez (§1.3). | Metin "önbellek üretilirken" ve "şu dağılımlar referans yolla" diye düzeltilsin. |
| S3b-04 | **P1 (yorum)** | **Aktif paydalı A (+0,098, p 0,0014) ana A'dan "daha güçlü kanıt" değildir.** Aynı 2019–2022 penceresi zorunlu paydayla A +0,070, B −0,064 verir (keşifsel); fark payda patikasından geliyor: (stajyer + çırak) / aktif payı Deprem-11'de %11,3 (2019) → %17,7 (2022) → %15,9 / %15,3 / %15,1 (2023–25), Donör-60'ta %8,5–10,1 arası ve düz. 2022 tabanına göre Deprem-11'de payda göreli olarak küçülüyor, hız mekanik olarak yükseliyor. Ayrıca payın (`kaza_g5p`: "iş kazası geçiren 4/1-a sigortalı") stajyer/çırak kazalarını kapsayıp kapsamadığı veri sözlüğünde yazmıyor; kapsamıyorsa aktif payda pay–payda uyumsuzluğu yaratır. Bu paydada ön dönem eğilimi %93 yüzdelikte (ana: %99,9; keşifsel, 1.000 çekiliş) ama yalnız 4 yıllık ve COVID yıllarını içeren pencereden. | Makalede aktif payda satırı payda patikası notuyla verilsin; "eğilim sorunu bu paydada yok, A anlamlı" okuması yapılmasın. SGK tanım sorusuna (DURUM.md'deki 4. madde) "stajyer kazaları iş kazası tablosunda mı?" açıkça eklensin. |
| S3b-05 | **P1 (yorum)** | **Farklı hedeflerdeki "durum 2" yalnız A'ya dayanıyor ve A'nın varsayımı bu serilerde de sağlanmıyor.** Sabit 2022 paydası (sayım) ve nüfus paydasında Deprem-11'in ön dönem eğilimi +0,064 ve +0,066/yıl, plasebo yüzdeliği %99,7 ve %100 (keşifsel, 1.000 çekiliş). A +0,17/+0,19 (p 0,0002) bu eğilimin 2,5 yıl taşınmasıyla büyük ölçüde açıklanır; B +0,014/+0,025 (p 0,81/0,64). Raporda "Durum 2" sütunu var; plan §4.2 cümlesi ("yön tutarlı; kanıt eğilim varsayımına bağlı") burada A'nın paralel eğilim varsayımına bağlı demektir. | Makalede: "ciddi kaza sayısı ve kişi başı yükü, 2022 tabanlı projeksiyonun üstünde ama ön dönem eğiliminin uzantısında" — sayım artışının büyük kısmı sigortalı artışıdır (A: +0,17 sayım vs +0,07 hız). "Durum 2" ifadesi sağlamlık cümlesi gibi kullanılmasın. |
| S3b-06 | P2 | **Sapma #1 ölçüsü küçük illeri seçiyor.** \|Δ net göç hızı\| ilk 10'un hepsi pozitif (net göç artışı) ve küçük iller: Gümüşhane +99,7‰, Çankırı +61,7, Kırıkkale +36,8, Bayburt +36,4, … Ağrı +25,6; mutlak olarak çok göç alan büyük iller (oran küçük kaldığından) listede yok. Hız ölçüsü plan metnine ("göç şoku") makul bir okuma ve sonuç görülmeden sabitlendi; ama yapı geçerliliği "depremzede göçü alan iller" değil. Sonuç zaten ana tahmine çok yakın (A +0,069, B −0,053). | Makalede ölçüyü adıyla yazın: "2023 net göç hızındaki artışın en büyük olduğu 10 il"; il-arası göç matrisi edinilirse (DURUM.md veri 6) keşifsel olarak "Deprem-11'den göç alan" tanımı. |
| S3b-07 | P2 | **Katman MDE'leri raporda yok** (plan §9 "≈ 0,14–0,20 log"). Denetçi (önbellekten, plan §6 formülü): Ağır-4/Orta-4 A MDE⁺ 0,145, MDE⁻ 0,134; B 0,195 / 0,185. Hafif-3 A 0,168 / 0,158; B 0,255 / 0,211. Ağır-4'te ±%15–20'den küçük etkiler saptanamaz. | Heterojenlik tablosuna MDE sütunu; "keşifsel, güç düşük" notu. |
| S3b-08 | P2 | **İl tablosunda θ_i^A − θ_i^B her ilde aynı (≈ 0,123)**: B, A'dan yalnız grup düzeyi eğilimle ayrılıyor, bu yüzden iller arası sıralama ve Spearman ρ (−0,32) birebir aynı; "A ve B'de ρ −0,32" iki bağımsız gözlem değildir. n = 11'de ρ = −0,32 anlamlı değildir (test de yapılmamalı, plan §5). | Tek ρ verilsin, "işaret ters yönde, n = 11" notuyla. |
| S3b-09 | P2 (bilgi) | **Eşit ağırlıklı Aort plasebo dağılımı 0 değil −0,054 merkezli ve sola çarpık** (q₀,₀₂₅ −0,218, q₀,₉₇₅ +0,079); aralık bu yüzden asimetrik ([−0,002; +0,296]). Neden: küçük donörlerde il θ_i ortalaması −0,24 (en küçük çeyrek), büyüklerde ≈ +0,01 (keşifsel, 400 çekiliş). Deprem-11'in büyüklük bileşimiyle (3 il en küçük çeyrekte: Kilis, Adıyaman, Şanlıurfa) beklenen ortalama −0,058 → **büyüklüğe bağlı değiştirilemezlik bulunmadı**; p = 0,054 bu açıdan adil. | Aralığın asimetrisi tabloda bir dipnotla açıklansın. |
| S3b-10 | P2 | **A'nın %5 eşiğine göre kırılganlığı özetlenmemiş.** Tedavi LOO'da A p ≤ 0,05: 5/11; donör LOO'da 53/60 (en büyük p 0,0596 İstanbul hariç); sağlamlık sürümleri arasında A'nın p'si 0,0014 – 0,37. B hiçbir sürümde p ≤ 0,05 değil (en küçük 0,169); 86 analizden 83'ü durum 4, 2'si (farklı hedefler) durum 2, A0 tek kestiricili. | Rapor özetine bu sayımlar; "A'nın anlamlılığı spesifikasyona duyarlı, B'nin anlamsızlığı değil" cümlesi. |
| S3b-11 | P2 | **LOO Elazığ ile OHAL-10 aynı analizdir** (aynı örneklem, aynı dağılım); tabloda iki ayrı satır sağlamlık sayısını şişirir. | Tabloda birleştirilsin ya da dipnot. |

## 3. Yorum (görev 4)

**Katmanlar.** Ağır-4'te A ≈ 0 (+0,004, p 0,97) ve B −0,068 (p 0,36); Orta-4'te A +0,115 (p 0,037), B −0,065
(p 0,39); Hafif-3'te A +0,076, B −0,024 (ikisi de anlamsız). Üç katman da durum 4. Bu tablo **yeniden yapım
yoğunluğuyla artan bir etki** öyküsünü desteklemiyor: yeniden yapımın en yoğun olduğu Ağır-4'te 2022 tabanına göre
bile artış yok, il düzeyinde doz ile θ_i arasındaki sıra ilişkisi de negatif (betimsel). Orta-4'teki A işareti tek
ile bağlı: Gaziantep (Deprem-11 ciddi kazalarının %30'u) çıkarıldığında Orta-3 için A −0,014, B −0,038; Gaziantep
tek başına A +0,154, B −0,086 (keşifsel). Orta-4'ün ön dönem eğilimi +0,065/yıl, plasebo yüzdeliği %100 (keşifsel,
1.000 çekiliş; Ağır-4 %94, Hafif-3 %95); A'nın +0,115'i bu eğilimin taşınmasıyla tutarlıdır. Altı katman testinden
birinin p < 0,05 çıkması, etkisiz durumda da sık görülür (yaklaşık %26, bağımsızlık varsayımıyla). Katman MDE'leri
0,15–0,25 log olduğundan katmanlarda "etki yok" da denemez: **heterojenlik bilgi vermez; keşifseldir, güç düşüktür.**

**Gaziantep ve LOO.** Tedavi LOO'da A'nın en büyük düşüşü Gaziantep'te (+0,068 → +0,033, p 0,37); diğer 10 LOO'da
A +0,061 … +0,084. Sayı ağırlıklı hedef (θ_T) Gaziantep'e ≈ %30 ağırlık verdiğinden bu beklenir; A'nın birincil
p = 0,040'ının tek bir il ve paralel eğilim varsayımına dayandığını gösterir. B'nin LOO aralığı −0,069 … −0,038, hiçbir
LOO'da anlamlı değil. Donör LOO (60) her iki kestiriciyi de neredeyse hiç oynatmıyor (A +0,062 … +0,073; B −0,061 …
−0,046): sonuç tek bir donöre bağlı değil.

**A0 > A > B sıralaması.** Taban ön dönem ortalaması A0 +0,181, 2022 tabanı A +0,068, eğilim düzeltmeli B −0,055.
Farklar, ön dönem eğiliminin (0,054/yıl) taban ile sonra dönem arasındaki uzaklıkla çarpımına yakın: ön dönem yıl
ortalaması 2019,8 → A0 − A ≈ 0,054 × 2,2 ≈ 0,12 (gözlenen 0,11); A − B ≈ 0,054 × 2,5 ≈ 0,13 (gözlenen 0,12)
(keşifsel aritmetik). A'nın yıllık profili de (2023 −0,05, 2024 +0,04, 2025 +0,09; birincil rapor) aynı eğimle
artıyor; 2025 hariç sürümün A'yı +0,043'e düşürmesi de bunun sonucu. Bütün sağlamlık sürümleri tek bir tabloyla
tutarlı: **sonuç, Deprem-11'in deprem öncesi göreli yükselişinin sürüp sürmediği varsayımına bağlıdır; veriler bu
iki okumayı ayırt edemiyor.**

**Farklı hedefler (durum 2).** Sayım ve kişi başı yük (sabit 2022 ve nüfus paydası) A'da +0,17 / +0,19 (p 0,0002);
fark (+0,10 log) Deprem-11'de sigortalı sayısının deprem sonrası göreli artışını yansıtır — yük artmış olabilir ama
bu hız (risk) değil, istihdam hacmidir. Üstelik bu serilerde de ön dönem eğilimi uçtadır (%99,7 / %100) ve B ≈ 0;
dolayısıyla "kaza yükü arttı" cümlesi de yalnız paralel eğilim varsayımı altında geçerlidir (S3b-05).

**Sağlamlık özeti.** 19 A/B sağlamlık sürümü (11 tedavi LOO dahil), eşit ağırlıklı Aort/Bort çifti ve 60 donör LOO'nun tamamı durum 4; birincil
karar ("ön dönem eğilim varsayımına bağlı, belirsiz") hiçbir plan içi sürümde değişmiyor. Değişen tek şey A'nın %5
eşiğine göre konumu (p 0,0014 – 0,37); bu kırılganlık, A'yı "sınırda anlamlı artış" diye sunmamak için ek bir
nedendir.

## 4. Önerilen makale metni (heterojenlik ve sağlamlık paragrafı)

> Önceden belirlenmiş hasar katmanlarında (keşifsel; tam sayım randomizasyon çıkarımı, katman MDE'leri 0,15–0,25
> log) yeniden yapım yoğunluğuyla artan bir etki görülmedi: en ağır hasarlı dört ilde 2022 tabanlı kestirim sıfıra
> yakındır (A +0,004, p 0,97; B −0,068, p 0,36), orta katmandaki pozitif A tahmini (+0,115, p 0,037) ise büyük ölçüde
> Gaziantep'ten gelir ve bu katmanın ön dönem eğilimi plasebo dağılımının ucundadır; üç katman da karar tablosunun
> 4. durumundadır. İl sırasıyla konut hasarı dozu arasındaki ilişki negatiftir (Spearman ρ = −0,32, n = 11;
> betimsel). Önceden belirlenmiş sağlamlık sürümlerinin tamamında — resmî OHAL-10 tanımı, her ilin ve her donörün
> tek tek çıkarılması, aktif sigortalı paydası, 2025'in dışlanması, 2016'nın eklenmesi, donör havuzu değişiklikleri,
> eşit il ağırlıkları ve iki gruplu sektör standardizasyonu — A pozitif (+0,033 … +0,098), B negatif (−0,069 …
> −0,003) kalır ve sonuç aynı durumdadır: "ön dönem eğilim varsayımına bağlı, belirsiz". A'nın anlamlılığı
> spesifikasyona duyarlıdır (p 0,0014–0,37; Gaziantep çıkarıldığında +0,033, p 0,37), B hiçbir sürümde anlamlı
> değildir. Tabanın ön dönem ortalaması alındığında tahminin büyümesi (+0,18) ve 2025 dışlandığında küçülmesi
> (+0,04), A'daki farkın deprem öncesindeki göreli yükselişin sürmesiyle uyumlu olduğunu gösterir. Sabit 2022 ve
> nüfus paydalarıyla ölçülen ciddi kaza sayısı ve kişi başı yükü 2022 tabanlı projeksiyonun üstündedir (A +0,17 ve
> +0,19), ancak bu farklı bir kestirim hedefidir — artışın büyük kısmı kayıtlı istihdamdaki genişlemedir — ve ön
> dönem eğilimine göre düzeltildiğinde kaybolur (B +0,01 ve +0,03).

(Metin 7 cümle. "Keşifsel" etiketli denetçi hesapları — Orta-3, katman eğilim yüzdelikleri, A0/A/B aritmetiği —
makaleye girecekse `docs/sapmalar.md`'ye "keşifsel, sonuç görüldükten sonra" kaydıyla. Cümle 2'deki "ön dönem
eğilimi plasebo dağılımının ucundadır" ifadesi bu keşifsel hesaba dayanır.)

## 5. Plan dışı denetçi hesapları (hepsi **keşifsel**, sonuç görüldükten sonra)

| Hesap | Sonuç | Kullanıldığı yer |
|---|---|---|
| Ön dönem eğilimi ve plasebo yüzdeliği (B tipi eğilim, yalnız ön dönem; ilk 1.000 çekiliş) | ana +0,0536 (%99,9 — planla aynı); aktif 2019–22 +0,042 (%93,1); zorunlu 2019–22 +0,057 (%99,5); sabit 2022 +0,064 (%99,7); nüfus +0,066 (%100); Ağır-4 +0,044 (%94,4); Orta-4 +0,065 (%100); Hafif-3 +0,049 (%94,5) | S3b-04, S3b-05, §3 |
| Zorunlu payda, 2019–2025 yıl kümesi | A +0,070, B −0,064 | S3b-04 |
| (stajyer + çırak) / aktif, grup × yıl | §2b S3b-04 | S3b-04 |
| Orta-3 (Gaziantep yok); Gaziantep tek; Kilis tek | A −0,014 / +0,154 / +0,258; B −0,038 / −0,086 / −0,265 | §3 |
| Katman MDE (önbellekten, plan §6 formülü) | S3b-07 | S3b-07 |
| Aort plasebosunda il büyüklüğü ile θ_i (400 çekiliş) | en küçük çeyrek −0,235, diğerleri −0,02…+0,02; D11 bileşimiyle beklenen −0,058 | S3b-09 |
| §10.4 θ_W 2025 hariç (plan içi, eksik kol) | §1.4 | S3b-01 |

## 6. Tekrarlanabilirlik notu

Denetçi kodu depo dışındadır (geçici klasör; bağımsız Poisson Newton çözücüsü, çekiliş üreteci, plan §5 p/aralık
formülleri, önbellek anahtarının yeniden üretimi). Kullanılan depo girdileri: `data/processed/panel_il_yil.csv`,
`il_sektor_sigortali.csv`, `sektor_ulusal_grup.csv`, `beklenen_std.csv`, SGK yıllıkları (yalnız
`sektor.parse_tablo17` üzerinden), `data/interim/saglamlik/*.npy` (salt okunur), `reports/sonuc_saglamlik.json`.
