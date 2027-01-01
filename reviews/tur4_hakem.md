# Denetim tur 4 — HAKEM kararı (eleştirmen ve savunucu raporları üzerine)

- **Tarih:** 2026-12-23
- **Rol:** Baş hakem / yayın kurulu editörü. Karar verilen raporlar: `reviews/tur4_elestirmen.md` (E-01…E-20),
  `reviews/tur4_savunucu.md`.
- **Denetlenen durum:** depo commit `7dbb99d` (çalışma ağacında yalnız iki tur 4 raporu izlenmiyor; inceleme
  boyunca proje dosyası değişmedi), `makale/build.py` (2026-12-22 15:43) ve teslim nüshası
  `Downloads\KSU-JES-deprem-isg-makale.pdf` (15:47). PDF metni ile `build.py` tartışılan bütün cümlelerde aynı.
- **Kural:** Hiçbir proje dosyası değiştirilmedi, commit/push yapılmadı. Hakem betikleri ve çıktıları proje dışında:
  `C:\Users\samic\AppData\Local\Temp\claude\s\573917913011\scratchpad\tur4\hakem\`
  (`h1_hakem.py` → `h1_out.txt`, `h2_bilgi.py` → `h2_out.txt`, `6331.txt` = Kanun PDF metni).
- **Kapsam dışı (kullanıcı kararı):** 11 illik tedavi grubu, birincil sonuç `kaza_g5p`, SDID'in karar kuralı dışında
  olması, ML'in eşlik etmesi. Bunlar yeniden tartışılmadı.

**Şiddet ölçeği (bu raporda):** P0 = sonucu geçersiz kılar; P1 = makalede yanlış ya da yanıltıcı, önemli bir iddia
veya önemli bir eksik beyan, teslimden önce düzeltilmeli; P2 = küçük hata ya da iyileştirme (bazıları ucuz olduğu
için yine de zorunlu listeye alındı); yok = düzeltme gerekmez.

---

## 1. Nihai karar: **KÜÇÜK DÜZELTME (minor revision), zorunlu listenin tamamı uygulanmak koşuluyla**

**Ana gerekçe.** Birincil sayılar üç ayrı uygulamada aynı çıktı: eleştirmenin statsmodels'i, savunucunun statsmodels
ve numpy IRLS'i, benim statsmodels GLM'im (A +0,0685, B −0,0547, eğilim 0,0538). Karar kuralı plana uygun
işletilmiş. Tartışılan duyarlılıkların hiçbiri karar durumunu değiştirmiyor: payda zamanlaması, ESAW tanımı,
kirlenme, aktif sigortalı paydası, 80 sağlamlık sürümü. Bulguların hiçbiri P0 değil. "Durum 4, belirsiz" sonucu
ayakta (§6).

**Büyük düzeltme neden değil?** Eleştirmenin "yeni analiz gerektiriyor" dediği dört P1'in (E-02, E-03, E-04, E-05)
hiçbiri tasarım değişikliği ya da yeni veri gerektirmiyor. E-02 ve E-03'ün sayıları bu turda üç tarafça hesaplandı
ve tutarlı. Makaleye her biri birer iki cümle olarak girer; projede de birer keşifsel betik ve sapma kaydı maddesi
gerekir. E-04 ve E-05 metin düzeltmesi. Eleştirmenin E-05'teki mekanizma iddiası da yanlış (§3.2).

**Savunucunun "küçük düzeltme" hükmü neden olduğu gibi kabul edilmedi?** Savunucu, eleştirmenin dokuz P1'inden
yalnız birini (E-07) P1 bıraktı. Bu fazla iyimser. Makalenin güvenilirlik iddiaları, tek tek küçük ama aynı yöne
bakan biçimde abartılı:

- "tahminden önce dondurulmuş" (Öz),
- "130/130 geçti" (Tablo 2; şu an yanlış),
- "%12'nin altını saptayamaz" (güç; eğilim yokmuş gibi),
- "bağımsız denetim" (YZ oturumları),
- "en sık" (Giriş).

Ayrıca hiçbir tarafın fark etmediği bir nokta var: önceden belirlenmiş **aktif sigortalı paydası** sağlamlık
satırında B −0,003 (`reports/sonuc_saglamlik.md`, analiz 3). Geometrik ortalama paydasıyla da B −0,019 ile −0,030
arasında. Durum 4 B'nin işaretine dayandığı için E-02 bir sınırlılık cümlesinden fazlasını, makalede açık bir
duyarlılık satırını gerektiriyor (P1).

Sonuç olarak 6 P1 ve 13 P2 var. Hepsi metin, tek bir depo komutu ve zaten hesaplanmış keşifsel sayılarla
kapanıyor. Tahmini iş bir iş günü. Düzeltilmiş PDF teslimden önce sayfa sayfa yeniden kontrol edilmeli.

---

## 2. Bulgu tablosu

| ID | Hakem hükmü | Nihai şiddet | Gerekçe (tek cümle) |
|---|---|---|---|
| E-01 | Kısmen (olgu: eleştirmen; "veri hattı kırık" nitelemesi: savunucu) | **P1** | Tablo 2'deki "130/130 geçti" teslim anında yanlıştı ve temiz klonda `build_panel.py` çıktı üretmiyor; ancak ham verinin 66 kaydı tutuyor, fark yalnız bir belge dosyası. |
| E-02 | Eleştirmen haklı | **P1** | Payda zamanlaması B'yi −0,055'ten −0,019/−0,030'a, önceden belirlenmiş aktif payda ise −0,003'e taşıyor; karar B'nin işaretine dayandığından makalede açık duyarlılık satırı gerekir. |
| E-03 | Kısmen | **P1** | Güç cümlesi eğilimi yok sayıyor (eleştirmen haklı); ama tek doğru model M2 değil, eşik kalıcılığa göre ≈ %10–25 aralığında (savunucu haklı), "sözcük anlamıyla doğru" savunması ise yanlış. |
| E-04 | Kısmen | **P1** | Öz/Abstract'taki "tahminden önce" nitelemesiz ve yanıltıcı (eleştirmen); Tartışma cümlesinin dilbilgisel okunuşu savunucununki, ama orada da aynı niteleme gerekir. |
| E-05 | Kısmen | P2 | "Mekanik olarak ≈ 0" yanlış (savunucu haklı: inşaat payı yalnız "diğer"den gelseydi +0,052 olurdu); "en sık" ise proje verisiyle çelişiyor (eleştirmen haklı). |
| E-06 | Eleştirmen haklı | **P1** | Tedavi illerinde geçici koruma altındaki ve kayıt dışı işgücü yoğun; tahmin hedefi ve sınırlılıkta adı yok; proje planı bunu tartışmayı vaat etmişti. |
| E-07 | Eleştirmen haklı (iki taraf hemfikir) | **P1** | 6331 md. 2(2)(b) yalnız "afet ve acil durum birimlerinin müdahale faaliyetleri"; Kanun metninden doğrulandı. |
| E-08 | Eleştirmen haklı; şiddet savunucununki | P2 | ESAW karşılığı g4 + g5p; cümle yanıltıcı, ama g4 + g5p ile de durum 4 (A +0,063, B −0,070). |
| E-09 | Kısmen | P2 | "Bağımsız" ve "aynı bulunmuştur" YZ oturumları için fazla güçlü; ama YZ beyanı makalede var ve sayısal yeniden hesap gerçekten tuttu. |
| E-10 | Kısmen | P2 | θ_T aralığının ucu θ_W satırından geliyor (eleştirmen haklı); "80'i aşkın" en çok 1 birim abartılı (savunucu haklı); 30/80 tutarsızlığı gerçek. |
| E-11 | Kısmen | P2 | Koşullu RI makalede doğru tanımlanmış (savunucu); "+0,025" belirsizliksiz verilmiş (eleştirmen); "bu nedenle" bağlacı gevşek. |
| E-12 | Kısmen (sayı: savunucu; öz: eleştirmen) | P2 | ω'da tam sıfır **8** (eleştirmen 10 dedi), en büyük 0,041, etkin N 38,97; "neredeyse eşit" yine de yanlış. |
| E-13 | Kısmen | P2 | Beyan eksik; etkisi küçük (eğilim 0,054–0,058), Elazığ LOO önceden var. |
| E-14 | Eleştirmen haklı | P2 | Seçilen iller küçük, net göç alan iller; "göç şoku en büyük" adı ölçüyü yanlış anlatıyor. |
| E-15 | Kısmen | P2 | Bulgular doğru nitelenmiş; Sonuç'taki politika cümlesi artışı yeniden yapıma bağlıyormuş gibi okunabiliyor. |
| E-16 | Savunucu haklı | yok | Makale "yolu" SHA + etiket olarak tanımlıyor, ek için ikisi de var; uzak depo zamanı iddia edilmiyor. |
| E-17 | Kısmen | P2 | `.npy` arşivi gerekli; ama toleranslı kapı önerisi dondurma garantisini zayıflatır (savunucu haklı). |
| E-18 | Eleştirmen haklı | P2 | README ve sözlük (A-06, A-08) eski; makaleyi etkilemiyor. |
| E-19 | Kısmen | P2 | Kaynak beyan edilmiş; ODbL ayrıştırma cümlesi zararsız ve önerilir; hukuki nitelik doğrulanamadı. |
| E-20 | Eleştirmen haklı (iki taraf hemfikir) | P2 | Komşu-10 yuvarlamaları (855,5; 16,6), Tablo 6 notu, Eşitlik 3, Şekil 2 yazı tipi. |

**Sayım:**

- Eleştirmen haklı: 7 (E-02, E-06, E-07, E-08, E-14, E-18, E-20).
- Savunucu haklı: 1 (E-16).
- Kısmen: 12.
- Nihai şiddet: P0 0, **P1 6** (E-01, E-02, E-03, E-04, E-06, E-07), P2 13, yok 1.

---

## 3. Çekişmeli noktaların çözümü ve hakem kanıtı

### 3.1 E-03 — Güç/MDE cümlesi

**Soru.** Makale (s. 6, `build.py:509`; s. 10, `:734`) şöyle diyor: "karar kuralı ciddi kazadaki %12,1'in (0,114
log) altındaki bir artışı %80 olasılıkla saptayamaz". Hangi eğilim modeli bu cümle için uygun?

**Hakem hesabı (`h1_hakem.py`, H-3; `h2_bilgi.py`).** Tek bir parametreli aile kurdum. Deprem-11'in ön dönem eğilimi
e₁₁ = 0,0536'nın 2024–25'e ρ oranında sürdüğü varsayıldı:

- A'nın sapması: +ρ·2,5·e₁₁
- B'nin sapması: −(1−ρ)·2,5·e₁₁

Gürültü olarak bütün ρ'larda aynı **koşullu** plasebo artıkları (sapma #5 regresyonu; artık SD 0,0287 / 0,0326)
kullanıldı. Plasebo eğilim dizisi savunucunun önbelleğinden (`tur4\plasebo_egilim.npy`) alındı. Bu dizi benim
yeniden ürettiğim regresyon katsayılarıyla (A 0,8195·e, B −1,5014·e) eleştirmenin bağımsız H9'una birebir uyuyor.
Donörlerde ima edilen kalıcılık A'dan **ρ ≈ 0,33**, B'den **ρ ≈ 0,40** (M2'ye karşılık gelir).

| ρ | P(durum 4 \| τ = 0) | P(durum 1 \| τ = 0) | Durum 1 için %80 güç τ (log) |
|---|---|---|---|
| 0 (eğilim 2022'de durur; A doğru) | 0,514 | 0,019 | 0,227 (%25,5) |
| 0,20 | 0,802 | 0,000 | 0,200 |
| **0,33 (donör kalıcılığı)** | **0,932** | 0,000 | **0,183 (%20,1)** |
| 0,39 | 0,968 | 0,000 | 0,175 (%19,1) |
| 0,50 | 0,976 | 0,000 | 0,160 |
| 0,70 | 0,878 | 0,000 | 0,133 |
| 1 (eğilim tam sürer; B doğru) | 0,511 | 0,030 | 0,093 (%9,7) |

Gözlenen durum 4'ün hangi etkilerle bağdaştığını da hesapladım:

| ρ \ τ | 0 | 0,05 | 0,10 | 0,15 | 0,20 | 0,25 |
|---|---|---|---|---|---|---|
| 0 | 0,51 | 0,96 | 0,84 | 0,33 | **0,009** | 0,000 |
| 0,33 | 0,93 | 0,88 | 0,39 | 0,021 | 0,000 | 0,000 |
| 1 | 0,51 | 0,06 | 0,000 | 0,000 | 0,000 | 0,000 |

(Tablo P(durum 4 \| τ, ρ) değerlerini verir.)

**Çözüm.**

1. **Makale cümlesi yanıltıcı.** Eğilim bilinirken MDE yalnız değiştirilebilirlik altında 0,114'tür. Bilinen eğilim
   altında 0,093 ile 0,227 arasında değişir; veriye dayalı merkez değeri ≈ 0,18'dir (+%19–20). Bu noktada eleştirmen
   haklı.
2. **Savunucunun "cümle sözcük anlamıyla dört modelin hepsinde doğru" savunması yanlış.** Kendi M3'ünde MDE 0,101'dir
   (benim tutarlı gürültümle 0,093). Bu durumda 0,101–0,114 arasındaki artışlar %80'den yüksek olasılıkla saptanır ve
   cümle sözcük anlamıyla da yanlış olur. Savunucunun M1'i (değiştirilebilirlik) eğilim bilindikten sonra ilgili bir
   senaryo değildir. M3 ve M4'te koşulsuz gürültü kullanması da M2 ile tutarsızdır: eğilime bağlı varyansı iki kez
   sayar. Ancak sayısal sonuç küçük ölçüde değişiyor (0,101 → 0,093; 0,235 → 0,227).
3. **Eleştirmenin M2'yi "bu panelin gerçek eğilim yapısı" diye sunması abartı.** ρ verilerle tanımlanamıyor. Gözlenen
   (A, B) çifti her ρ ile uyumlu: A − B ≈ 2,5·e₁₁, iki kestiricinin τ̂'si her ρ'da 0,011 içinde uzlaşıyor (H-3 son
   tablo). Örtük τ̂, ρ = 0'da +0,07'den ρ = 1'de −0,06'ya iniyor. Belirsizlik tam olarak buradan doğuyor. Savunucunun
   dayandığı tur3a uyarısı ("⅓ kalıcılık bir alt sınır gibi okunmalı", `tur3a_sonuc_denetimi.md:83`) savunucunun kendi
   üst ucunu (M4, ρ = 0, %27) zayıflatıyor. O uyarı doğruysa makul aralık ρ ∈ [⅓, 1] olur ve MDE ≈ %10–20 çıkar. Bu
   uyarı bir yorumdur, kanıt değildir. Bu yüzden aralığın tamamı verilmeli.
4. **"Belirsiz sonuç neredeyse kaçınılmaz" mı?** Küçük etkiler için evet. Makul ρ aralığında (0,2–0,7) etkisiz bir
   grupta durum 4 olasılığı 0,80–0,98. Kural yanlış pozitife karşı koruyucu: P(durum 1 \| τ = 0) ≤ 0,03. Durum 4
   büyük etkiler hakkında bilgi de taşıyor: ρ ne olursa olsun τ ≥ 0,20 log (+%22) ile bağdaşmıyor (en büyük olasılık
   0,009). Bu yönüyle savunucu haklı. Bu olumlu bilgi makaleye girmeli.

**Doğru cümle (Yöntem, s. 6):** "Güç analizine göre karar kuralı, değiştirilebilirlik varsayımı altında ciddi
kazadaki %12,1'in (0,114 log) altındaki bir artışı %80 olasılıkla saptayamaz. Deprem-11'in ön dönem eğilimi hesaba
katıldığında bu eşik, eğilimin 2024–2025'te ne ölçüde sürdüğüne bağlıdır: karşılaştırma illerinde gözlenen kalıcılıkta
(yaklaşık üçte bir) ≈ %19–20, eğilim tam sürerse ≈ %10, hiç sürmezse ≈ %25'tir; etkisiz bir grupta kuralın 'belirsiz'
sonucu verme olasılığı bu aralıkta %51 ile %98 arasındadır (keşifsel; sonuç görüldükten sonra hesaplanmıştır)."

**Sınırlılıklar (s. 10):** "Tasarım, değiştirilebilirlik altında %12'nin, ön dönem eğilimi hesaba katıldığında eğilimin
kalıcılığına bağlı olarak %10–25'in altındaki artışları güvenilir biçimde saptayamaz. Buna karşılık gözlenen 'belirsiz'
sonuç, eğilim kalıcılığından bağımsız olarak yaklaşık %22'nin (0,20 log) üstündeki bir artışla bağdaşmamaktadır
(keşifsel)."

### 3.2 E-05 — Bileşim kanalı ve "en sık"

**Hakem hesabı (H-2).** 2022 ulusal ciddi kaza hızları (100 bin sigortalı başına):

- diğer 401, ulaştırma 798, inşaat 991, imalat 1.915, madencilik 5.215;
- ekonomi geneli 941,6; inşaat dışı 935,8.

Ciddi kaza **sayısındaki** pay: imalat %54,9, diğer %23,5, inşaat %11,0.

Deprem-11'in sabit 2022 λ'larıyla bileşim endeksi 955,4'ten 962,6'ya (2024) ve 946,0'a (2025) gidiyor; log
ortalaması **−0,001**. Pay değişimi: inşaat +8,58 puan, diğer −4,80, imalat −3,44, ulaştırma −0,38. Donör-60'ın
endeksi 936,8'den 908,1 ve 889,9'a düşüyor (**−0,041**; imalat −2,60, diğer +1,65). Göreli kayma **+0,040**.

İnşaattaki 8,58 puanlık kazanç başka kaynaklardan gelseydi:

- yalnız "diğer"den: **+0,052**;
- yalnız imalattan: **−0,087**;
- ekonomi ortalaması karışımından: +0,003.

**Çözüm.**

- **Mekanizma: savunucu haklı.** Bileşim katkısı payını kaybeden sektörlerin hızına bağlıdır; "tanım gereği ≈ 0"
  değildir. Katkının küçük çıkması ampiriktir: kayıp hem düşük riskli hizmetlerden hem yüksek riskli imalattan gelmiş.
- **Hiçbir tarafın söylemediği bir nüans:** raporlanan θ_T − θ_W'nin küçük pozitif değeri (A +0,023) Deprem-11'deki
  inşaat artışından gelmiyor; Deprem-11'in kendi endeksi düz. Değer, **karşılaştırma illerinde imalat payının
  düşmesinden** geliyor. Savunucunun "Deprem-11'in bileşimi donörlere göre daha riskli hâle gelmiştir" cümlesi
  sayısal olarak doğru ama inşaat hikâyesine kanıt değil.
- **"En sık": eleştirmen haklı, iki taraf da hemfikir.** Proje verisinde inşaat ciddi kazada ne sayıca (%11) ne
  hızca (991 ≈ 942) "en sık" sektörlerden. İfade yalnız ölüm için savunulabilir (23,3 / 7,1). İfade proje verisiyle
  çelişiyor ve düzeltilmeli. Bu ucuz bir metin düzeltmesi, şiddet P2.

### 3.3 E-04 — Ön-kayıt söylemi ve "bu seçeneği ortadan kaldırmıştır"

**Metin:** "Tek bir kestiricinin raporlanması bu belirsizliği gizler ve araştırmacının tercihine göre birbirine zıt
iki sonuçtan birinin sunulmasına izin verirdi. Yorum kuralının tahminden önce yazılmış olması bu seçeneği ortadan
kaldırmıştır." (`build.py:700–704`, PDF s. 10).

**Çözüm.**

- **Okunuşta savunucu haklı.** Cümlede "bu seçenek", iki zıt sonuçtan birini seçme seçeneğidir. Kural (plan §4.2:
  "Tek bir kestirici sonradan seçilmez") bu seçeneği gerçekten kaldırıyor. Eleştirmenin itirazı (sonuç büyük ölçüde
  belliydi) cümlenin söylemediği bir şeyi çürütüyor.
- **Eleştirmen ise iki noktada haklı.**
  1. "Tahminden önce" ifadesi burada da nitelemesiz. Kural, iki basit tahmin görüldükten sonra yazıldı
     (plan §0, satır 16–19).
  2. Öz (`build.py:229`, "etki tahmininden önce") ve Abstract (`:244`, "frozen before estimation"), Yöntem'deki
     doğru ifadeyi ("plandaki kestiricilerle ilk etki tahmini yapılmadan önce", PDF s. 4) taşımıyor. Yalnız özü okuyan
     okur ön-kayıt algısı ediniyor. Makalenin kendi Yöntem metniyle çelişen bir Öz cümlesi P1'dir.
- **Şiddeti sınırlayan nokta:** Birincil sonucun işaretler bilinerek seçilmesi, sonucu "belirsiz"e doğru iter, yanlış
  pozitife doğru itmez. Bu yüzden ikinci cümlenin ("birincil sonuç … sonra seçilmiştir") Öz'e eklenmesi güçlü
  öneridir, zorunlu değildir. Nitelemenin kendisi zorunludur.

### 3.4 E-01 — Test ve manifest

**Hakem koşusu:**

- `pytest -p no:cacheprovider -q` → `FAILED tests/test_saglamlik.py::test_manifesto_uyumlu`. Kendi çıktımda yalnız son
  satırları gördüm; iki tarafın 129/130 sayısıyla tutarlı.
- `make_manifest.py --check` → `1 fark: ('external/geo/KAYNAK.md', 'a25681c0…')`, çıkış 1.
- `git log`: `KAYNAK.md` 2026-12-22 12:52:32'de (`72c7ef5`) eklenmiş. Manifest en son `764b52a` (12-18) ile
  değişmiş. Diğer üç `KAYNAK.md` (eurostat, sbb, tuik) manifestte.
- `build_panel.py:55–59`: fark varsa "çıktı yazılmadı" yazıp 1 döndürüyor.

**Çözüm.**

- Olgu tümüyle eleştirmenin söylediği gibi. Makale Tablo 2'deki "130 geçti" teslim nüshasında yanlış.
- Savunucu nitelemede haklı: veri bütünlüğü bozulmamış, koruma tasarlandığı gibi çalışmış. "Veri hattı kırık" ifadesi
  abartılı.
- Şiddet yine de P1: makalenin üç katkısından biri yeniden üretilebilir panel. Okurun ilk denemesi hata veriyor ve
  makaledeki sayısal bir iddia yanlış. İş büyüklüğü dakikalar.
- Düzeltme yolu `--write` olmalı (diğer `KAYNAK.md`'ler manifestte). Savunucunun seçimi doğru.

### 3.5 E-02 — Payda zamanlaması: sınırlılık mı, duyarlılık mı?

**Hakem hesabı (H-1; kendi GLM uygulamam):**

| Maruziyet | A | B | Ön dönem eğilimi | Durum |
|---|---|---|---|---|
| Aralık stoku (birincil) | +0,0685 | −0,0547 | 0,0538 | 4 |
| √(S_{t−1}·S_t) | +0,0985 | **−0,0185** | 0,0499 | 4 |
| √(S_{t−1}·S_t), 2017'de 2016 stoku kullanılmadan | +0,0985 | −0,0304 | 0,0534 | 4 |
| *Plan §10.3 aktif 4/1-a paydası, ön dönem 2019–2022 (önceden belirlenmiş; `sonuc_saglamlik.md`)* | +0,098 (p 0,0014) | **−0,003** (p 0,95) | — | 4 |

**Referans ayı.** SGK 2025 Bölüm 1 çalışma kitabında "Aralık", "December", "yıl sonu" ya da "yıllık ortalama"
ifadesini aradım; Tablo 1.10 başlığında ve METAVERİ sayfasında yok. **Referans ayı doğrulanamadı.** Bu, tur 2'nin
V2-19 ve A-08 bulgularıyla aynı.

**Çözüm.** Eleştirmen haklı; savunucunun P2'ye indirmesi yanlış.

- Karar kuralı (durum 1/2/3 ile 4 arasındaki ayrım) B'nin **işaretine** dayanıyor.
- İki makul payda varyantında B sıfıra 0,003–0,03 log mesafede. Aktif payda satırında B pozitif olsaydı sonuç durum 2
  olurdu: "yön tutarlı; A anlamlı".
- Durum yine de değişmiyor ve durum 2 de "kanıt eğilim varsayımına bağlı" demek olurdu. Yani ana sonucun içeriği
  korunuyor.
- Ancak Öz'deki "B %5,3 azalma" sayısının büyüklüğü paydaya duyarlı ve okura bu söylenmeli.

**Karar:** Yalnız sınırlılık cümlesi yetmez. Yöntem'de açık bir **keşifsel duyarlılık satırı** ve aktif payda
satırına gönderme gerekir. Ayrıca sapma kaydına #10 girilmeli ve hesap proje betiğine taşınmalı. Yeni RI gerekmez,
çünkü karar işarete dayanıyor.

### 3.6 E-12 ve E-16

- **E-12:** `sonuc_birincil.json → birincil.C.omega`'da 60 ağırlık var:
  - tam sıfır **8**;
  - ≤ 0,001 olan 9, ≤ 0,002 olan 11;
  - en küçük pozitif 0,00069, en büyük 0,0411;
  - etkin N 38,97, toplam 1.

  Eleştirmenin "10" sayısı yanlış, savunucunun "8" ve "52'sine yayılmış" ifadesi doğru. "Neredeyse eşit" yine de
  yanlış: en büyük ağırlık eşit ağırlığın (1/60) 2,5 katı ve etkin N 39/60. Bu ifade plan §4.3'teki donör
  plasebolarından taşınmış.
- **E-16:** Ana plan için makale (PDF s. 4) yolu açıkça tanımlıyor: "SHA-256 özeti ve sürüm denetim etiketiyle
  (plan-v1)". Ek plan için de ikisi var: `plan-v1-ek-ml` etiketi 01:27:08, commit `10ba768`, kodda SHA koruması.
  ML sonuç commit'i `d4e50e9` 01:28:20. İkisi birlikte 01:28:30'da push edilmiş; ana plan ise sonuçlardan 46 dakika
  önce (22:33:31 / 23:19:52). Makale push zamanı iddia etmiyor. Bu yüzden "aynı yolla" sözcük anlamıyla doğru ve
  düzeltme gerekmez. İsteğe bağlı olarak, ana planın uzak depo zaman damgası bir güç olarak eklenebilir.

### 3.7 E-09 — "Bağımsız denetim"

**Metin:**

- PDF s. 4: "Bütün sonuçlar, analizden ayrı yürütülen üç denetim turunda bağımsız olarak yeniden hesaplanmış ve aynı
  bulunmuştur."
- Tablo 2: iki satır "Bağımsız denetim: …".
- YZ niteliği yalnız s. 11'deki beyanda geçiyor: "ayrı yapay zeka oturumlarında yapılan bağımsız yeniden
  hesaplamalar".

**Çözüm.**

- Uygulama bağımsızlığı gerçek; farklı kodla yeniden hesap yapıldı. Ajan bağımsızlığı yok: aynı araç, aynı yazar
  gözetimi. Okur Yöntem'de "bağımsız denetim"i insan ekibi diye okur.
- "Aynı bulunmuştur" sayısal yeniden hesap için doğru. Ama denetimler bir **P0 yorum hatası** buldu
  (`tur3c_ml_denetimi.md:108` S3c-01: "etki saptanamadı" yorumu yanlış) ve eksik raporlama kalemleri tespit etti
  (S3-01, S3-02, S3b-01). Bunlar sapma #4, #8 ve #9 ile düzeltildi. Cümle, denetimlerin hiçbir şey bulmadığı
  izlenimini veriyor.
- İki taraf da eleştirmenin önerdiği metne razı. Şiddet P2, ama ucuz olduğu için zorunlu listede.
- Ek gözlem: "üç denetim turu" sayısı da belirsiz; proje tur 1, 2, 2b, 3a–c'den söz ediyor. Metin
  "denetim turlarında" denebilir.

### 3.8 Hemfikir olunan noktalar (kısa onay)

- **E-07:** Kanun metnini (`hakem\6331.txt`, pdftotext) okudum. md. 2(2)(b) aynen "Afet ve acil durum birimlerinin
  müdahale faaliyetleri." Onay.
- **E-08:** g4 + g5p sayıları savunucu S5'te. Durum değişmiyor. Onay, şiddet P2.
- **E-06, E-14, E-18, E-20:** Onay. E-06'da `docs/proje_plani.md`'nin "Kayıt dışı işçilik … alt sınır yorumu"
  satırını gördüm; vaat edilmiş ama yapılmamış bir madde.
- **E-10:** Sağlamlık tablosunda 20 iki-kestiricili satır var (9 tasarım + 11 tedavi LOO). 60 donör LOO ile 80;
  OHAL-10 = LOO-Elazığ olduğu için tekil sayı 79. Aralık ucu +0,016 ve p 0,62, θ_W 2025 hariç satırından geliyor.
  `bulgular_ozeti.md:130` "30'u aşkın" diyor. İki tarafın olguları doğru.

---

## 4. Tarafların hataları

### Eleştirmen

1. **E-05 mekanizması yanlış.** "İnşaat/diğer oranı ≈ 1 olduğundan bileşim katkısı sıfıra yakın çıkmak zorunda"
   önermesi doğru değil. Kayıp yalnız "diğer"den gelseydi katkı +0,052 olurdu. Belirleyici olan, payı kaybeden
   sektörlerin hızı.
2. **E-12 sayısı yanlış:** tam sıfır ağırlık 8, eleştirmen 10 dedi.
3. **E-03:** Tek bir kalıcılık modelini (M2) "bu panelin gerçek eğilim yapısı" diye sundu. ρ tanımlanamıyor;
   doğru ifade bir aralıktır.
4. **E-04:** Tartışma cümlesindeki "bu seçenek" ifadesini sonucun öngörülemezliği iddiası gibi okudu.
5. **E-16:** "Aynı yolla" ifadesini uzak depo zaman damgası iddiası gibi okudu.
6. **E-01:** "Veri hattı kırık" nitelemesi abartılı; ham verinin 66 kaydı tutuyor.
7. **E-17:** Önerdiği "SHA ya da < 1e-10 tolerans" kapısı dondurma garantisini zayıflatır. Doğru çözüm arşivlemektir.
8. **Kaçırdığı, kendi lehine kanıt (E-02):** Önceden belirlenmiş aktif payda satırında B −0,003. Bu, E-02'nin önemini
   eleştirmenin yazdığından daha güçlü gösteriyor.
9. **E-10:** "Şişirilmiş" nitelemesi ağır. Fark en çok 1 analiz; asıl sorun aralıkta hedeflerin karışması.

### Savunucu

1. **E-03'te mantık hatası:** "Cümle dört modelin hepsinde doğru (MDE ≥ 0,101)" savunması yanlış. MDE 0,101 < 0,114
   olduğunda 0,101–0,114 arasındaki artışlar saptanır ve cümle M3'te yanlış olur.
2. **E-03 modellemesi:**
   - M1 (değiştirilebilirlik) eğilim bilindikten sonra ilgili değil, ama P(durum 4 \| 0) = 0,40 ile tabloya girmiş.
   - M3 ve M4'te koşulsuz gürültü kullanılmış; M2 ile tutarsız.
   - Dayandığı tur3a uyarısı ("⅓ alt sınır") kendi %27 üst ucunu zayıflatıyor.
3. **E-02:** "Sonuç çoklu ölçüm varsayımına sağlam … aktif sigortalı paydası … değişmiyor" dedi ama bu satırda
   B'nin −0,003 olduğunu, yani işaretin sınırda kaldığını söylemedi. Şiddeti bu yüzden düşük takdir etti.
4. **E-05:** "Deprem-11'in bileşimi donörlere göre daha riskli; θ_T − θ_W bununla uyumlu" dedi. Göreli kaymanın
   kaynağının donörlerdeki imalat düşüşü olduğunu, Deprem-11'in kendi endeksinin düz kaldığını belirtmedi.
5. **Şiddet takdiri:** E-04 (Öz Yöntem'le çelişiyor), E-06 (tedavi illerinin işgücü yapısı) ve E-01 (makaledeki yanlış
   sayısal iddia) P2'ye indirilmemeliydi.

### İki tarafın hemfikir olduğu ama eksik kalan nokta

İki taraf da E-02 için "durum değişmez" deyip konuyu kapattı. Durumun değişmediği doğru. Ama B'nin işaretinin
paydaya bu kadar duyarlı olduğu ve aktif payda satırının (−0,003) bunu zaten gösterdiği iki raporda da yok. Bunun
dışında hemfikir olunan yanlış bir olgu bulmadım. 6331 metni, Komşu-10 yuvarlamaları, sektör hızları, payda
duyarlılık sayıları ve imputasyon sayılarını kendim doğruladım.

---

## 5. Zorunlu düzeltme listesi (öncelik sırasıyla)

| # | Bulgu | Ne değişecek | İş |
|---|---|---|---|
| 1 | E-07 | Giriş, `build.py:296–298`: "…6331 sayılı İş Sağlığı ve Güvenliği Kanunu'na göre Kanun, afet ve acil durum birimlerinin müdahale faaliyetlerine uygulanmaz (md. 2/2-b); yeniden yapım işleri bu istisnaya girmez." Kaynakçaya: "6331 sayılı İş Sağlığı ve Güvenliği Kanunu. (2012, 30 Haziran). *Resmî Gazete*, 28339." | 10 dk |
| 2 | E-01 | `.venv/Scripts/python scripts/make_manifest.py --write` → `pytest` (130/130 beklenir) → commit. Tablo 2 hücresini komut çıktısından doldurun. | 15 dk |
| 3 | E-04 | **Öz:** "…yorum kuralı, bu kestiricilerle ilk etki tahmininden önce dondurulmuş bir analiz planında belirlenmiştir." **Abstract:** "…fixed in an analysis plan frozen before the first estimation with these estimators." 200 sözcük sınırı için başka yerden kısaltın, ör. "Social Security Institution (SSI) yearbooks" → "SSI yearbooks". **Katkı paragrafı (s. 2–3)** aynı nitelemeyi alsın. **Tartışma `:703–704`:** "Yorum kuralının bu kestiricilerle tahminden önce yazılmış olması, sonradan tek bir kestiricinin seçilmesini engellemiştir; ancak iki basit tahminin işaretlerinin ayrıştığı, kural yazılırken biliniyordu." | 30 dk |
| 4 | E-03 | s. 6 ve s. 10'daki iki güç cümlesi §3.1'deki metinle değişsin. Projede hesap betiğe taşınsın (ör. `scripts/kesif_guc_kalicilik.py`, plasebo eğilimleri yeniden üretilerek) ve `docs/sapmalar.md`'ye "keşifsel, sonuç görüldükten sonra" etiketiyle #11 girilsin. | 2–3 sa |
| 5 | E-02 | Yöntem "Kayıt Kırılmaları ve Payda Seçimi" sonuna: "Sigortalı sayısının referans ayı (yıl sonu ya da yıllık ortalama) yayımlanmış metaveriden doğrulanamamıştır. Payda yıl sonu stoku varsayılıp ardışık yıl sonlarının geometrik ortalaması maruziyet alındığında A +0,099, B −0,019 ile −0,030 arasında olmakta; önceden belirlenmiş aktif sigortalı paydasıyla B −0,003'tür. Karar durumu değişmemekle birlikte B'nin negatif büyüklüğü payda tanımına duyarlıdır (keşifsel)." Sınırlılıklara "il × ay sigortalı verisi" eklensin. Sapma kaydı #10; betik projeye. | 1–2 sa |
| 6 | E-06 | Tahmin Hedefleri ilk cümlesi: "…4/1-a kapsamındaki kayıtlı çalışanlar arasında SGK'ya bildirilen ciddi iş kazası…". Sınırlılıklar: "Kayıt dışı çalışanlar ve geçici koruma altındaki işgücü (tedavi illerinden Hatay, Gaziantep, Kilis ve Şanlıurfa'da yoğun) paydada yer almaz; kazaları bildirilmiyorsa etki sıfıra doğru, kaza sonrası kayda alınıyorsa yukarı yanlı olabilir; yön belirsizdir." | 15 dk |
| 7 | E-05 | Giriş `:278`: "İnşaat, iş kazalarının en ağır sonuçlandığı sektörlerden biridir." ("en sık" çıksın). Tartışma `:720` sonrası: "Bunun başlıca nedeni, ulusal ciddi kaza hızının inşaatta (2022'de 100.000'de 991) ekonomi ortalamasına (942) yakın olması ve bölgede inşaatın payını hem düşük riskli hizmetlerden hem de yüksek riskli imalattan almasıdır; θ~T~ − θ~W~'deki küçük pozitif değer ise Deprem-11'deki inşaat artışından çok karşılaştırma illerinde imalat payının düşmesinden kaynaklanmaktadır." | 20 dk |
| 8 | E-08 | Yöntem `:420`: "ESAW'ın 'üç günden uzun iş göremezlik' tanımı SGK metaverisine göre '4 gün' ve '5 gün ve üzeri' sütunlarının toplamına karşılık gelir; birincil sonuç, bundan yaklaşık %5–9 daha dar olan 5+ sütunudur. İki sütunun toplamıyla karar durumu değişmemektedir (A +0,063, B −0,070; keşifsel)." Sözlükte A-06 düzeltmesi. | 20 dk |
| 9 | E-09 | Yöntem `:416`: "…analizden ayrı YZ oturumlarında yürütülen denetim turlarında yeniden hesaplanmış, sayısal fark bulunmamış; denetimlerin bulduğu eksik raporlama ve bir yorum hatası düzeltilmiştir (sapma kaydı #4, #8, #9)." Tablo 2: "Bağımsız denetim" → "Ayrı oturumda (YZ) denetim". | 10 dk |
| 10 | E-12 | `:623`: "…birim ağırlıkları 60 ilin 52'sine yayılmıştır (etkin karşılaştırma ili sayısı 39; en büyük ağırlık 0,041)." | 5 dk |
| 11 | E-10 | s. 9: θ_T için aralık "+0,033 ile +0,098" verilsin, θ_W satırları ayrı anılsın. s. 11: "Bulgular önceden belirlenmiş bütün sağlamlık sürümlerinde (11 tedavi ve 60 karşılaştırma ilinin tek tek çıkarılması ile 9 tasarım değişikliği) aynıdır." `bulgular_ozeti.md` aynı ifadeye getirilsin. | 20 dk |
| 12 | E-11 | s. 8 "…koşullu testte" → "…ön dönem büyüklüğüne koşullu testte". 0,025 cümlesine: "(keşifsel; artıklara göre %95 aralık A için [−0,030; +0,078], B için [−0,039; +0,086], p ≈ 0,4; etkisiz bir grupla ayırt edilemez)". | 10 dk |
| 13 | E-14 | "göç şoku en büyük 10 il" → "2023 net göç hızındaki değişimin en büyük olduğu 10 karşılaştırma ili". | 5 dk |
| 14 | E-20 | Komşu-10 855,6 → 855,5; 16,7 → 16,6. Tablo 6 notu "RMSE, göreli RMSE, MDE ve zamanda plasebo sütunları plan dondurulmadan önce hesaplanmıştır" diye sınırlansın. Eşitlik 3'te "Etki" düz yazılsın. Şekil 2 yazı tipi Şekil 1 ile eşlensin. | 30 dk |
| 15 | Hepsi | PDF yeniden üretilsin ve her sayfa render edilip kontrol edilsin (başlık sayfa dibinde kalmasın; Abstract ≤ 200 sözcük). | 30 dk |

**Toplam:** ≈ 1 iş günü. #4 ve #5'in proje betiğine taşınması işin büyük kısmı.

**İsteğe bağlı (önerilen) iyileştirmeler:**

- E-04: Öz/Abstract'a "birincil sonuç değişkeni iki basit ön tahmin görüldükten sonra seçilmiştir" yan cümlesi
  (güçlü öneri).
- E-13: Sınırlılıklara bir cümle: 2018–19 kur krizi, COVID-19, 2020 Sivrice; eğilim 0,054–0,058; donör havuzunda
  İzmir 2020 ve Düzce 2022.
- E-15: Tartışma `:725`'e "(betimsel; yeniden yapıma atfedilemez)" eklensin. Sonuç'ta "mutlak kaza yükündeki artış"
  → "kayıtlı istihdamla birlikte artan mutlak kaza yükü".
- E-05: İnşaatta ölümcül olmayan kazaların eksik bildirilme olasılığı sınırlılığa eklenebilir.
- E-16: "Ana plan sonuçlardan 46 dakika önce uzak depoya gönderilmiştir" güç olarak eklenebilir.
- E-17: 15 dondurulmuş `.npy` (≈ 2 MB) Zenodo'ya ya da depoya, SHA'lar değişmeden. README'ye platform notu. Tabloları
  JSON'dan dolduran adım.
- E-18: README "Yöntem" ve alt başlık güncellensin; sözlük A-08 ("Aralık" → "referans ayı doğrulanamadı"). Depo adı
  kullanıcı kararı.
- E-19: `LICENSE-data`'ya "`komsu1` sütunu ve `config/iller.csv` komşuluk bilgisi ODbL 1.0 kapsamındadır" cümlesi;
  SGK/TÜİK koşul bağlantıları.

---

## 6. Ana sonuç (durum 4, belirsiz) ayakta mı?

**Evet, ayakta.** Dayanaklar:

1. Birincil A/B üç bağımsız uygulamada 1e-5 düzeyinde aynı.
2. Karar durumu tartışılan bütün duyarlılıklarda 4 kalıyor:
   - payda zamanlaması (iki varyant),
   - aktif payda,
   - g4 + g5p,
   - Elazığ ve COVID dışlama (eleştirmen H11),
   - 80 sağlamlık sürümü.
3. ρ analizi belirsizliğin kaynağını açıkça gösteriyor. Gözlenen A ve B, eğilimin her kalıcılık düzeyiyle uyumlu.
   Örtük etki ρ = 0'da +%7'den ρ = 1'de −%6'ya uzanıyor. Beş ön dönem yılı ρ'yu belirleyemiyor. "Belirsiz" hükmü
   verinin gerçek durumunu yansıtıyor.

**Yorumda iki ince ayar gerekiyor:**

- **(a) "Belirsiz" bilgisiz değil.** Kalıcılıktan bağımsız olarak ≈ %22'nin üstündeki artışlarla bağdaşmıyor.
  Küçük etkiler (≤ %10) için ise neredeyse kaçınılmaz bir sonuç; tasarım bunları ayırt edemez.
- **(b) B'nin "−%5,3" büyüklüğü bir bulgu gibi okunmamalı.** Makul payda varyantlarında −%0,3 ile −%3 arasında.
  Makale B'yi zaten "azalma" diye yorumlamıyor; bu düzeltmeyle tutarlı kalır.

Eleştirmenin ve savunucunun hiçbir bulgusu sonucu "etki var" ya da "etki yok" yönüne çevirmiyor.
