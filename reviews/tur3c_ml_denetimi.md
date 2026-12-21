# Denetim tur 3c — ML karşı-olgusal eki

> Kapsam: `docs/on_analiz_plani_v1_ek_ml.md` (etiket `plan-v1-ek-ml`), `src/deprem_isg/ml.py`,
> `scripts/ml_karsi_olgusal.py`, `tests/test_ml.py`, `reports/ml_kor_tanilar.md`, `reports/sonuc_ml.md`/`.json`,
> `data/interim/ml/*.npy`; yorum için `reports/sonuc_birincil.md`, `reports/zamanda_plasebo.md`,
> `reports/bulgular_ozeti.md` (izlenmeyen dosya, denetim anındaki hâli).
> Yöntem: depo dışında, `ml.py`'yi içe aktarmadan yazılmış bağımsız kod (scikit-learn 1.10.0, numpy 2.5.5,
> pandas 2.2.3). Girdiler: `data/processed/panel_il_yil.csv`, `data/processed/il_sektor_sigortali.csv` ve Tablo 1.7
> (projenin ham yıllık ayrıştırıcısı `sektor.parse_tablo17` ile **yalnız 2019–2022** okundu). En çok 8 süreç.
> Depoda bu rapor dışında hiçbir dosya değiştirilmedi.

## Hüküm: **DOĞRULANDI** (hesap ve sızıntı) — yorum katmanında **1 P0**

Bütün sayılar bağımsız kodla bit düzeyinde (|fark| < 5·10⁻¹⁵) yeniden üretildi; sızıntı bulunmadı; dondurma sırası
git'te doğru. Ancak ML sonucunun **sunumu** (özellikle `reports/bulgular_ozeti.md` §2 "Katkı" ve özet paragrafı)
verinin desteklemediği bir okuma yapıyor: "etki saptanamadı" sonucu yalnız rastgele ormana özgüdür; eğilimsiz ML
öğrenicileri (ortalama, lasso) %5'te anlamlıdır ve ormanı onlardan ayıran düzeltme plasebolarda görülmemiş
büyüklüktedir (S3c-01, S3c-02).

## 1. Yeniden hesap tablosu

**1a. Deprem-11 θ_T (taban 2022, 2024–25) ve LOO-CV (Donör-60, ağırlık 2022 sigortalı)**

| Öğrenici | Raporlanan θ_T | Bağımsız θ_T | θ_2024 / θ_2025 (bağımsız) | Raporlanan LOO-CV | Bağımsız LOO-CV |
|---|---|---|---|---|---|
| ortalama | +0,06427 | +0,06427 (fark 2·10⁻¹⁶) | +0,04713 / +0,08141 | 0,00641 | 0,006407 |
| ridge | −0,00444 | −0,00444 | −0,02221 / +0,01333 | 0,01127 | 0,011268 |
| lasso | +0,06505 | +0,06505 | +0,04713 / +0,08298 | 0,00654 | 0,006541 |
| **orman** | +0,04194 | +0,04194 (fark 1·10⁻¹⁶) | +0,02478 / +0,05909 | 0,00622 | 0,006221 |
| gbm | +0,02953 | +0,02953 | +0,02025 / +0,03882 | 0,00763 | 0,007630 |

Lasso'nun 2024 tahmini ortalamayla aynıdır (+0,047125…): lasso 2024'te bütün katsayıları sıfırlayıp yalnız ağırlıklı
sabite iner.

**1b. Plasebo çekilişleri (`cekilisler.npy` ilk R satırı; her çekilişte 49 donörle yeniden eğitim)**

| Dağılım | Yeniden üretilen çekiliş | Kayıtlı `.npy` ile en büyük |fark| |
|---|---|---|
| ortalama | 1000 (tamamı) | 5,6·10⁻¹⁶ |
| lasso | 200 | 9,0·10⁻¹⁶ |
| orman | 100 | 3,3·10⁻¹⁶ |
| gbm / ridge | 50 / 50 | 3,4·10⁻¹⁶ / 4,4·10⁻¹⁵ |
| zp_ortalama / zp_orman | 1000 / 100 | 5,8·10⁻¹⁶ / 3,6·10⁻¹⁶ |

Kayıtlı dağılımlarla p: orman 0,2120 (5000), ortalama 0,0300, lasso 0,0340 — raporla aynı.

**1c. ML zamanda plasebosu (taban 2020, ön 2017/2019/2020, sahte sonra 2021–22; panel ≤ 2022'ye kırpılarak)**

| Öğrenici | Raporlanan | Bağımsız | RI p (kayıtlı dağılım) |
|---|---|---|---|
| ortalama | +0,068 | +0,06794 | 0,340 |
| ridge | +0,030 | +0,02953 | — |
| lasso | +0,069 | +0,06860 | — |
| orman | +0,068 | +0,06760 | 0,192 (yüzdelik 90,5) |
| gbm | +0,055 | +0,05528 | — |

**1d. Ek planın sayısal beyanları**

| Beyan | Bağımsız değer | Durum |
|---|---|---|
| corr(orman, A) = 0,97 (5000 çekiliş) | 0,973 | doğru |
| corr(orman, B) = 0,31 | 0,309 | doğru |
| corr(orman, ortalama) = 0,98 | 0,980 (1000) | doğru |
| b(2024) = 0,296, b(2025) = 0,046 | 0,296 (HC0 SE 0,26); 0,046 (SE 0,45) | doğru; SE'ler raporda yok |
| ZP sahte θ +0,068, p 0,19 | +0,0676, p 0,192 | doğru |

**1e. Denetçinin ek hesapları (raporlarda yok)**

| Hesap | Sonuç |
|---|---|
| Orman − ortalama, Deprem-11 | **−0,0223** |
| Orman − ortalama, donör plaseboları (1000) | ort. +0,005, SD 0,006, aralık [−0,018; +0,023] → Deprem-11 farkı **1000 çekilişin hepsinin altında** |
| Orman − ortalama, ZP'de Deprem-11 | −0,0003 (ön dönemde orman ortalamadan ayrılmıyor) |
| LOO-CV farkı orman − ortalama (eşli, il bazında) | −0,00019, SE 0,00020 (z = −0,92); il bootstrap'ında orman en iyi %81, ortalama %19 |
| Ağırlıkların etkin örneklem büyüklüğü (Kish) | **7,3** (İstanbul ağırlığın %33,6'sı; Ankara %9,2, İzmir %7,4) |
| Yaklaşık iç içe seçim (her çekilişte 49 eğitim ilinin LOO hatasıyla seçim) | orman %96,2, ortalama %3,8; p 0,182 → 0,182 (ilk 1000; değişmez) |
| Orman tohum duyarlılığı (plan tohumu + 15 tohum) | θ_T +0,038…+0,045 (plan tohumu +0,042); LOO 0,00619…0,00634 (hepsi < ortalama); p 0,18…0,26 |
| D11 özelliklerini donör ortalamasına çekme (eğitilmiş orman sabit) | hepsi: +0,0245 (θ → +0,066 ≈ ortalama); 4 eğilim özelliği: +0,010; tek özellik en çok +0,006 |
| Eğilim özellikleri çıkarılmış modeller | orman +0,047 (LOO 0,00625), lasso +0,065, gbm +0,033 |
| D11'in donörlere göre ağırlıklı grup ortalaması farkı (il SD birimi) ve 2000 plasebo grubu içindeki yüzdeliği | lgsyh_kisi −2,1 (%0,1); stajyer_cirak_payi +2,1 (%99,9); lk_egim +1,8 (%100); sig_nufus −1,7 (%0,7); lr_ort_fark +1,4 (%99,8); lr_egim +1,35 (%99,4); plasebo gruplarında aynı farkın SD'si 0,5–0,8 |

## 2. Sızıntı ve kör kural (görev 1)

- **Özellikler yalnız ≤ ref.** `ozellikler` yalnız `on` yıllarını ve `ref` yılını okur; 2018 dışarıda. Bağımsız kodum
  Tablo 1.7'yi yalnız 2019–2022 için okuyup, ZP'de paneli ≤ 2022'ye kırparak aynı sayıları verdi; dolayısıyla 2023+
  veri özelliklere girmiyor. `tests/test_ml.py::test_ozellikler_ref_sonrasini_kullanmaz` 2023+ değerleri 7 ile
  çarpıp özelliklerin değişmediğini sınıyor; testler geçiyor (4/4).
- **Plasebolarda sahte tedavi illeri eğitimden çıkarılıyor; iç CV yalnız eğitimde.** `_plasebo` eğitim kümesini
  `iller − grup` olarak kurar; `StandardScaler`, `RidgeCV` (GCV) ve `LassoCV` (5 katlı) pipeline içinde yalnız
  `X_e` ile uydurulur. Bağımsız kodum ölçekleyiciyi ve iç CV'yi yalnız 49 eğitim iliyle kurup 200 lasso çekilişini
  10⁻¹⁵ düzeyinde aynı üretti; ölçekleme 60 il üzerinden yapılsaydı bu eşitlik olmazdı.
- **Kör kip.** `--kor`'da sonuç dönemi hesapları `p[p.plaka.isin(don)]` ile yalnız donörlerdir; ZP Deprem-11'i
  `p[p.yil <= 2022]` ile kullanır (plan §4.3'e uygun). `girdiler()` paneli ve Tablo 1.7'yi (2019–2025) bütünüyle
  belleğe yükler, ancak hiçbir hesap Deprem-11'in 2023+ satırını kullanmaz. Kör kural yalnız ML sayıları içindir:
  A'nın Deprem-11 sonucu (+0,068, p 0,040) ek plan yazılırken biliniyordu ve `ortalama` öğrenicisi A ile plasebolarda
  0,997 korelelidir; yani `ortalama`nın Deprem-11 sonucu dondurmadan önce fiilen öngörülebilirdi (ek plan §0 bunu
  "sonuç görüldükten sonra" diye zaten beyan ediyor).
- **Git sırası.** `plan-v1-ek-ml` → 10ba768 (01:27:08; ek plan, SHA dosyası, `ml.py`, betik, kör tanılar);
  d4e50e9 (01:28:20; `sonuc_ml.*`). Sıra doğru. `ml.py` ve ek plan etiketten bu yana değişmedi; betikte yalnız
  rapor metnine 7 satırlık "Zorunlu notlar" eklendi (sayılara etkisi yok). Ek plan SHA'sı (CRLF→LF) ve 7 `.npy`
  SHA'sı şu an planla aynı.
- **`--tahmin` koruması** (depo dışı kopyada denendi): ek plan bir bayt değişince "RET: … SHA uyuşmuyor"; bir
  `.npy` 1e-9 değişince "RET: plasebo_orman.npy değişmiş"; SHA dosyası yoksa `FileNotFoundError` ile durur. Sınırları
  S3c-09'da.

## 3. Bulgular

### S3c-01 (P0) — "Etki saptanamadı" öğreniciye özgü; özetteki "bu varsayımla bile ayırt edilemiyor" cümlesi yanlış

`reports/bulgular_ozeti.md` §2: "ML, A'nın varsayımının (eğilimsizlik) donör davranışıyla uyumlu olduğunu veriyle
gösteriyor. Bu varsayımla bile Deprem-11'deki artış istatistiksel olarak ayırt edilemiyor." Veri tersini söylüyor:
eğilimsizliğin ML karşılığı olan `ortalama` +0,064 (p 0,030) ve lasso +0,065 (p 0,034) %5'te anlamlıdır; A da
(p 0,040). Ormanın p'si 0,21'e, eğilimsizlik varsayımı yüzünden değil, Deprem-11'in özellik profiline dayanan
−0,022'lik bir düzeltme yüzünden çıkıyor (S3c-02). Sonuç cümlesi plan §5'e uygun ("ML karşı-olgusalına göre etki
saptanamadı"), ama makale ve özet şunu da söylemeli: (i) sonuç öğrenici seçimine duyarlıdır; (ii) seçim LOO-CV'de
istatistiksel olarak ayırt edilemeyen bir farka dayanır (S3c-03); (iii) eğilimsiz ML öğrenicileri A ile aynı yönde
ve anlamlıdır. Özet paragrafındaki "rastgele orman … etki saptamadı" cümlesi de bu bağlam olmadan yanıltıcıdır.
**Eylem:** §2 "Katkı" maddesini ve özet paragrafını §5'teki metinle değiştir; ikincil tabloyu (ortalama, lasso
p'leri) makale ana metninde bir cümleyle an.

### S3c-02 (P1) — Ormanın Deprem-11 düzeltmesi plasebo dağılımının kapsamadığı bir dışdeğerleme

Donör plasebolarında orman ile ortalama neredeyse aynıdır (fark SD 0,006, aralık [−0,018; +0,023]); Deprem-11'de
fark −0,022 ve 1000 çekilişin hepsinin altında. Neden: Deprem-11 grup olarak donörlerden birçok özellikte 1,4–2,1 il-SD
uzakta ve bu farklar 2000 plasebo grubunun %0,1–0,7'lik ya da %99,4–100'lük uçlarında — gelir, stajyer/çırak payı,
sigortalı/nüfus ve ön dönem eğilimleri. Plasebo grupları bu bölgeye hiç düşmediği için RI p'si yalnız "donör içi" gürültüyü ölçer, modelin
Deprem-11'in özellik profilindeki dışdeğerleme hatasını ölçmez. Düzeltmenin dörtte biri–yarısı eğilim
özelliklerinden (nötrleştirme +0,010; eğilimsiz orman +0,047), kalanı tek bir özelliğe bağlanamayan düzey/yapı
özelliklerinden geliyor. **Önden doğrulama yok:** ZP'de (taban 2020) orman Deprem-11 için ortalamadan ayrılmıyor
(−0,0003); yani ormanın Deprem-11'e özgü düzeltmesinin tedavi öncesi dönemde doğru çıktığına dair kanıt yok.
**Eylem:** sonuç raporuna "orman − ortalama farkı ve plasebo yüzdeliği" satırı ekle; yorumda düzeltmenin
doğrulanmamış olduğunu yaz.

### S3c-03 (P1) — Seçim kuralı kırılgan: fark gürültü düzeyinde, etkin örneklem ≈ 7

Orman ile ortalama arasındaki LOO-CV farkı −0,00019 (≈ %3), eşli SE 0,00020 (z −0,92); il bootstrap'ında orman
%81 oranında en iyi. Ağırlıklar (2022 sigortalı) Kish etkin örneklemini 60'tan **7,3**'e indiriyor; İstanbul tek
başına %34. Yani "en düşük LOO-CV" kuralı pratikte büyük metropollerdeki birkaç hatayla karar veriyor. Seçim tohuma
karşı sağlam (16 tohumun hepsinde orman < ortalama; θ_T +0,038…+0,045), iç içe seçim de p'yi değiştirmiyor
(S3c-08). Sorun kuralın uygulanması değil, kuralın ayırt edemediği iki öğrenicinin farklı sonuç vermesi
(p 0,03 ↔ 0,21). Önceden belirlenmiş kural bağlayıcıdır; ancak makale bunu "ML etki bulmadı" diye değil, "seçilen
öğrenici etki saptamadı; eşdeğer başarıdaki eğilimsiz öğreniciler A ile aynı sonucu verdi" diye anlatmalıdır.

### S3c-04 (P1) — "ML, donörlerden eğilimin sürmediğini öğrenir" iddiası güçlü yazılmış

b(2024) = 0,30 (SE 0,26), b(2025) = 0,05 (SE 0,45): tam doğrusal kalıcılık (2 ve 3) reddediliyor, ama kısmi kalıcılık
(örneğin 2025'te 0,9'a kadar) reddedilmiyor. Bu regresyon il tek tek eğimlerinin kalıcılığını ölçer; il eğimleri beş
noktadan kestirildiği için geçici şokları da içerir (yalnız Poisson gürültüsüyle güvenilirlik 0,89–0,93; aşırı
yayılım bunu düşürür) ve ağırlıklı etkin örneklem 7'dir. Deprem-11'in agrega eğilimi ise donör plaseboları içinde
%99,94 yüzdelikte (`sonuc_birincil.md`); donör illerin tipik eğim aralığından öğrenilen ilişki bu uç noktaya taşınamaz.
Ayrıca eğilim özellikleri CV'ye neredeyse hiçbir şey eklemiyor (eğilimsiz orman LOO 0,00625 ↔ 0,00622). Doğru okuma:
"il özellikleri — ön dönem eğilimi dahil — 2–3 yıllık değişimi öngörmüyor"; "ML eğilimin sürmediğini öğrendi" değil.

### S3c-05 (P2) — Ek planın ZP beyanı doğru; "A'nın tahminine eşittir" eşleşmesi tesadüftür

Deprem-11 sahte θ +0,068 (orman), +0,068 (ortalama), +0,069 (lasso); p 0,19 / 0,34. Aynı soru için Poisson A'nın kendi
zamanda plasebosu +0,052 (p 0,37, `zamanda_plasebo.md`). ZP penceresi farklıdır (taban 2020 COVID yılı, 1–2 yıllık
ufuk, 3 ön nokta); +0,068 = +0,068 eşitliği "A'nın etkisinin tamamı eğilimdir" diye okunmamalı. Doğru okuma: ML'in hiçbir
öğrenicisi Deprem-11'in ön dönem göreli artışını öngöremedi; eğilim kalıcıysa bütün ML öğrenicileri A gibi yukarı
yanlıdır. "Yukarı yanlı" yönü doğru.

### S3c-06 (P2) — corr(orman, A) = 0,97 doğru ama Deprem-11'de daha zayıf bir yakınlık

Korelasyon plasebo grupları içindir. Deprem-11'de orman A'dan 0,026 aşağıda, ve bu fark plasebolarda görülmemiş
büyüklükte (S3c-02). "A'dan bağımsız kanıt değildir" sonucu geçerli; yanına "Deprem-11'de A'dan ayrılması doğrulanmamış
bir özellik düzeltmesinden gelir" eklenmeli.

### S3c-07 (P2) — Hedef, ağırlık ve θ ölçeği

Model ağırlıklı (2022 sigortalı) log hız değişimi kare hatasını küçültür; θ ise sayılar toplamının oranıdır ve exp(ŷ)
geri dönüşümü Jensen yanlılığı taşır. Bu yanlılık plasebo dağılımlarının ortalamasında görünür ve küçüktür
(−0,002…+0,006); RI sıra istatistiğiyle çalıştığı için çıkarıma etkisi önemsiz. Asıl etki ağırlıklandırmadadır:
öğrenme ve seçim fiilen büyük metropollere göre yapılır (ESS 7,3), Deprem-11 ise orta büyüklükte illerdir. 60 gözlem
/ 17 özellik düzeninde lasso'nun 2024'te sıfıra inmesi ve ridge'in ortalamadan kötü olması, özelliklerde öngörü sinyali
olmadığını gösteriyor; orman ve gbm'in ortalamaya göre yaptığı düzeltmeler bu nedenle büyük ölçüde gürültü-eğilimli
dışdeğerlemedir.

### S3c-08 (P2) — RI'de öğrenici seçiminin çekiliş başına yinelenmemesi

Seçim 60 donörün hepsiyle yapıldı (sahte tedavi illerinin sonuç dönemi dahil); plasebolarda seçim yinelenmedi. Yaklaşık
iç içe uygulamada (60-il LOO hatalarını her çekilişin 49 eğitim iline kısıtlayarak) orman %96 seçiliyor ve p değişmiyor
(ilk 1000 çekilişte 0,182 → 0,182). Etki ihmal edilebilir; plasebo SD'leri öğreniciler arasında zaten aynı (≈ 0,030).
Asıl kaynak S3c-02/03'tür.

### S3c-09 (P2) — Koruma sınırları

`--tahmin` ek plan SHA'sını çalışma ağacındaki `.sha256` dosyasıyla karşılaştırır (git etiketiyle değil; ikisi birlikte
değiştirilebilir); eksik `.npy` sessizce atlanır ve hata ancak yüklemede çıkar; `ml.py` ve betiğin kendisi SHA ile
korunmaz. Git `ml.py`'nin etiketten beri değişmediğini gösteriyor, ama ML tahmininin dondurmadan önce korumasız bir
yoldan (örneğin doğrudan `ml.theta_ml`) hesaplanmadığını git kanıtlayamaz; dondurma ile sonuç commit'i arasında 72 sn
var (bağımsız hesabım beş öğrenicinin Deprem-11 θ'sını 16 sn'de verdi, yani süre tutarlı). Öneri: korumaya `git
rev-parse plan-v1-ek-ml` ile `git diff --quiet plan-v1-ek-ml -- src/deprem_isg/ml.py` denetimi eklenebilir.

### S3c-10 (P2) — Testler sonuçtan sonra eklendi; plasebo dışlama testi yok

`tests/test_ml.py` 6af9cf9'da (sonuç commit'inden sonra) eklendi. Testler sızıntıyı yalnız özellik düzeyinde ve
bilinen etkinin geri kazanımını sınıyor; "plasebo çekilişinde sahte tedavi illerinin hedefi değişince θ değişmez"
türünden bir test yok (bu denetimin bağımsız yeniden üretimi bunu fiilen doğruladı).

### S3c-11 (P2) — Yüzde dönüşümü

`bulgular_ozeti.md` özetinde ormanın aralığı "(−2,2…+9,9)"; e^0,0937 − 1 = %9,8. `sonuc_ml.md`'deki log değerler doğru.

## 4. Tasarım değerlendirmesi (görev 3, özet)

- **Hedef ve ölçek:** 2022'ye göre log hız değişimi A ile aynı ölçekte ve tutarlı; tek taban yılı 2022'nin gürültüsünü
  hem hedefe hem özelliklere (lr_ref, lr_son_degisim) taşır, ancak nötrleştirme bu özelliklerin Deprem-11 θ'sına
  etkisini küçük gösterdi (≤ 0,004).
- **60 gözlem, 17 özellik, ESS 7:** öğrenilebilir sinyal yok; bu, ML'in A–B sorusunu çözemeyeceği anlamına gelir. ML
  burada "özellik ayarlı eğilimsizlik" kestiricisine indirgenir.
- **Seçim kuralı:** önceden belirlenmiş ve dürüst uygulanmış, fakat ayırt edemediği seçenekler arasında sonucu
  belirliyor; makale öğrenici duyarlılığını açıkça vermeli.
- **RI:** her çekilişte yeniden eğitim doğru ve sızıntısız; seçim yinelenmemesi önemsiz. Önemli sınır,
  değiştirilebilirliğin özellik uzayında da bozulmasıdır: Deprem-11 plasebo gruplarının hiç uğramadığı bir özellik
  bölgesinde olduğundan, ormanın p'si dışdeğerleme belirsizliğini içermez.
- **Ek planın beyanları:** corr 0,97/0,31/0,98, b katsayıları ve ZP +0,068 (p 0,19) sayısal olarak doğru. Okuma
  olarak "ML A'ya çok yakın olacaktır" plasebolar için doğru, Deprem-11 için kısmen (orman A'dan 0,026 aşağıda).

## 5. Önerilen makale metni (görev 4)

> Birincil sonuçlar görüldükten sonra yazılıp ML tahmini hesaplanmadan önce dondurulan bir ek analizde,
> karşı-olgusalı 60 karşılaştırma ilinde 2022 ve öncesine ait 17 il özelliğinden 2022→2024 ve 2022→2025 ciddi kaza
> hızı değişimini öğrenen modellerle de kurduk. Özellikler bu değişimi neredeyse hiç öngörmedi: önceden belirlenmiş
> kuralla seçilen rastgele ormanın çapraz doğrulama hatası, karşılaştırma illerinin ağırlıklı ortalama değişiminden
> yalnızca %3 düşüktü ve bu fark istatistiksel olarak ayırt edilemez. Rastgele orman θ_T = +0,042 (+%4,3; %95
> randomizasyon aralığı −0,022…+0,094; p = 0,21) ile etki saptamadı; eşdeğer başarıdaki ağırlıklı ortalama ve lasso
> öğrenicileri ise A'ya yakın +0,064 ve +0,065 (p = 0,030 ve 0,034) verdi. Ormanı bu öğrenicilerden ayıran düzeltme
> deprem bölgesinin özellik profiline (düşük gelir, yüksek stajyer–çırak payı, hızlı artan ön dönem kaza hızı)
> dayanır; bu büyüklükte bir düzeltme plasebo gruplarında görülmedi ve tedavi öncesi dönemde doğrulanamadı. Tedavi
> öncesi sahte testte ise bütün öğreniciler deprem bölgesinin 2021–22 göreli artışını yaklaşık +0,068 log ıskaladı
> (p = 0,19); bu nedenle ML karşı-olgusalı A'dan bağımsız bir kanıt değildir, ön dönem artışının sürüp sürmeyeceği
> sorusunu çözmez ve önceden belirlenmiş karar kuralının "belirsiz" sonucunu değiştirmez.

**ML'in projedeki rolü (sunum önerisi).** ML başlıkta ya da özette yöntemsel katkı olarak öne çıkarılmamalı; tek
cümlelik bir duyarlılık sonucu olarak verilmeli: "il özellikleri deprem olmadan kaza hızı değişimini öngörmüyor; bu
yüzden veri güdümlü karşı-olgusal da eğilimsizlik varsayımına (A) indirgeniyor ve A–B ayrımını çözemiyor." Bu, olumsuz
ama bilgilendirici bir bulgudur. `bulgular_ozeti.md` özetindeki ML cümlesi şöyle değiştirilebilir: "Karşılaştırma
illerinin deneyiminden öğrenen makine öğrenmesi karşı-olgusalları ön dönem artışını öngöremedi; seçilen rastgele orman
etki saptamadı (+%4,3, p = 0,21), eşdeğer başarıdaki eğilimsiz öğreniciler ise A ile aynı sonucu verdi (+%6,6, p = 0,03)."

## 6. Yeniden üretim

Denetim betikleri depo dışındaydı (geçici klasör; `ortak.py` özellik/hedef/öğrenici/θ/LOO, `ana.py` Deprem-11 θ, LOO-CV,
plasebo ve ZP yeniden üretimi, `ek.py` tohum, nötrleştirme ve eğilimsiz modeller). Süreç sayısı 8. Denetim sırasında
çalışma ağacında başka kaynaklı değişiklikler (`DURUM.md`, `reports/sonuc_saglamlik.json`, izlenmeyen `makale/`,
`reports/bulgular_ozeti.md`) vardı; bu denetim bunlara dokunmadı.
