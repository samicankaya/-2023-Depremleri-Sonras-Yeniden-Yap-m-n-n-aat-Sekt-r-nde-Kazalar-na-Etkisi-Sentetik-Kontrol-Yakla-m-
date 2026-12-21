# Denetim tur 3a — Faz 2 sonuç denetimi (birincil ve ikincil tahminler)

**Denetlenen:** `reports/sonuc_birincil.md` ve `.json` (commit `62c8999`), `scripts/tahmin.py` (commit `52d78ab`),
dondurulmuş plan `docs/on_analiz_plani_v1.md` (etiket `plan-v1`).
**Yöntem:** Bütün tahminler, depo dışında geçici bir klasörde yazılmış bağımsız kodla yeniden hesaplandı
(statsmodels GLM Poisson ve ayrıca elle yazılmış bir Poisson IRLS; `src/deprem_isg/tahmin.py` ne çağrıldı ne
kopyalandı). Çıkarım (p, aralık, yüzdelik, Holm, karar, koşullu RI, M*) plan §4.2, §5, §7, §8 formüllerinden
yazıldı. Depoda bu rapor dışında hiçbir dosya değiştirilmedi.

## Hüküm: **DOĞRULANDI**

Raporlanan her sayı bağımsız olarak yeniden üretildi; en büyük mutlak fark 2·10⁻¹³ (kayan nokta düzeyi).
Kayıtlı plasebo dağılımlarından 9'u (`A_imp`, `B_imp` ve 7 ikincil `ik_*`; her biri 10.000 çekiliş; yalnız
`C_agrega` yeniden kurulmadı) aynı çekilişlerle bağımsız kodla sıfırdan yeniden kuruldu ve eleman eleman tutuyor; yani dağılımlar plan §4.1/§5'teki
kestiricinin dağılımlarıdır ve çekiliş sırası koşullu RI maskesiyle hizalıdır. Karar durumu (4) ve sonuç cümlesi
plana uygun. Sessiz sapma bulunmadı. **P0 yok.** Plan §4.3 ve §2'nin istediği iki betimsel sayı raporda eksik (P1),
ve yorumda dikkat edilmesi gereken bir bulgu var: B'nin negatif işareti, bu büyüklükte ön dönem eğilimi olan
etkisiz gruplarda beklenen değerdir (S3-03, keşifsel).

## 1. Yeniden hesap tablosu

### 1.1 Birincil (`kaza_g5p`, offset log `sigortali`, 71 il, yıllar 2017 + 2019–2025)

| Nicelik | Rapor | Denetçi | Fark |
|---|---|---|---|
| A θ_2023 | −0,051104488 | −0,051104488 | < 10⁻¹³ |
| A θ_2024 | +0,043362966 | +0,043362966 | < 10⁻¹³ |
| A θ_2025 | +0,093629502 | +0,093629502 | < 10⁻¹³ |
| **A θ_T** | **+0,068496234** | **+0,068496234** | < 10⁻¹³ |
| A ön dönem D×yıl (2017/2019/2020/2021) | −0,2746 / −0,1859 / −0,0959 / −0,0889 | aynı | < 10⁻¹³ |
| B θ_2023 | −0,093670755 | −0,093670755 | < 10⁻¹³ |
| B θ_2024 | −0,052979182 | −0,052979182 | < 10⁻¹³ |
| B θ_2025 | −0,056489144 | −0,056489144 | < 10⁻¹³ |
| **B θ_T** | **−0,054734163** | **−0,054734163** | < 10⁻¹³ |
| B eğilim katsayısı D·(t−2022) (tam model) | +0,053778466 | +0,053778466 | < 10⁻¹³ |
| Ön dönem eğilimi (yalnız 2017, 2019–2022) | +0,053637102 | +0,053637102 | < 10⁻¹³ |
| Ön dönem eğilim yüzdeliği (10.000 çekiliş; plasebolar sıfırdan) | %99,94 | %99,94 (≥ olan 6 çekiliş) | 0 |
| A: p / aralık / yüzdelik | 0,0402 / [+0,0028; +0,1242] / 98,0 | 0,040196 / [+0,002792; +0,124214] / 98,00 | 0 |
| B: p / aralık / yüzdelik | 0,2804 / [−0,1180; +0,0371] / 14,0 | 0,280372 / [−0,118041; +0,037145] / 14,01 | 0 |
| C: p / aralık (C nokta tahmini rapordan) | 0,0932 / [−0,0077; +0,1057] | 0,093191 / [−0,007665; +0,105656] | 0 |
| C τ, rapordaki ω ve λ ile yeniden | +0,044799 | +0,044799 | < 10⁻¹⁵ |
| Aralık sıra indeksi m (R = 10.000) | 250. ve 9.751. sıra | m = 249 → s₍₂₅₀₎, s₍₉₇₅₁₎ | — |
| "0 aralıkta" ⇔ "p > 0,05" | — | A, B, C ve 7 ikincilde tutarlı | — |
| Karar durumu | 4 | 4 (işaretler farklı) | — |
| M* | 0,0000 | 0 (B aralığı zaten 0'ı içeriyor) | — |
| Δ^SD tablosu (M = 0; 0,005; 0,01; 0,02) | [−0,118; +0,037] … [−0,344; +0,263] | aynı | < 10⁻¹³ |
| Koşullu RI alt kümesi | 2.963 | 2.963 (T₁₁ = 45.776; kapalı ve açık sınırla aynı) | 0 |
| Koşullu A: p / aralık | 0,1019 / [−0,0075; +0,1229] | 0,101889 / [−0,007521; +0,122934] (m = 73) | 0 |
| Koşullu B: p / aralık | 0,4636 / [−0,1188; +0,0530] | 0,463563 / [−0,118787; +0,052992] | 0 |
| corr(A, B) / corr(A, C) plasebo | — / 0,89 | 0,278 / 0,891 | — |
| PPML olay çalışması β (2017…2025) ve kümeli SE (G/(G−1), 71 küme) | rapor §1.3 | 7 katsayı ve 7 SE aynı | < 10⁻¹³ |

Çekiliş dosyası: 10.000 satırın hepsi Donör-60'tan, satır içinde tekrarsız 11 il, 10.000 farklı küme.
SHA kontrolleri: plan (LF) `9f13c082…`, panel (LF) `d6325c2c…`, plan §14'teki 15 plasebo dosyası — hepsi tutuyor.
`scripts/tahmin.py` 52d78ab'den bu yana değişmemiş; `src/` ve `tests/` `plan-v1` etiketinden bu yana değişmemiş.

### 1.2 İkincil (§8)

Dört Holm hipotezinin hepsi ve üç "diğer kestirici" yeniden hesaplandı (θ_W: offset log `E_kaza_g5p_std`;
`gig_gun`: offset log `kaza`; `olum`: 2018 dahil, A'da D×1[t=k] k ∈ {2017, 2018, 2019, 2020, 2021}).

| Sonuç | Kestirici | θ_T rapor | θ_T denetçi | p rapor → denetçi | Aralık | Holm p rapor → denetçi |
|---|---|---|---|---|---|---|
| olum | A | +0,153009 | +0,153009 | 0,1516 → 0,151585 | aynı | 0,3708 → 0,370763 |
| kaza | B | −0,111325 | −0,111325 | 0,0770 → 0,076992 | aynı | 0,3080 → 0,307969 |
| gig_gun | B | +0,083799 | +0,083799 | 0,1236 → 0,123588 | aynı | 0,3708 → 0,370763 |
| θ_W | B | −0,055801 | −0,055801 | 0,2482 → 0,248175 | aynı | 0,3708 → 0,370763 |
| olum (diğer) | B | +0,126194 | +0,126194 | — (plasebo yok) | — | — |
| kaza (diğer) | A | +0,054134 | +0,054134 | 0,2912 → 0,291171 | aynı | — |
| gig_gun (diğer) | A | +0,030665 | +0,030665 | 0,3592 → 0,359164 | aynı | — |
| θ_W (diğer) | A | +0,045339 | +0,045339 | 0,1122 → 0,112189 | aynı | — |

Holm sırası: kaza 4·0,0770 = 0,308; gig_gun 3·0,1236 = 0,371; olum max(0,371; 2·0,1516) = 0,371; θ_W
max(0,371; 0,248) = 0,371. Raporla aynı. 7 ikincil plasebo dağılımı (`ik_*.npy`) 10.000 çekilişin tamamında
bağımsız kodla en çok 1,6·10⁻¹³ farkla yeniden üretildi.

## 2. Bulgular

| ID | Önem | Bulgu | Öneri |
|---|---|---|---|
| S3-01 | **P1** | **Plan §4.3 "ağırlıklı ön dönem farkının eğilimi" raporda yok.** Plan bunu C için açıkça "Raporlananlar" arasında sayıyor. Denetçi hesabı (rapordaki ω ile; Deprem-11 agrega log hızı − ω-ağırlıklı donör log hızı; 2017, 2019–2022 üzerinde OLS eğimi): **+0,028 log/yıl** (fark −0,424, −0,376, −0,326, −0,322, −0,282). Bu, C'nin (+0,045) ön dönem eğiliminin bir kısmını taşıdığını, dolayısıyla A'yı bağımsız biçimde desteklemediğini sayıyla gösterir (plan §4.3 sınırlılık (i) ile uyumlu). | Sonuç raporuna eklensin (betik değişikliği değil, eksik raporlama; `docs/sapmalar.md`'ye "raporlama tamamlandı" notu yeterli). |
| S3-02 | **P1** | **θ_T − θ_W (plan §2, kompozisyon kanalının betimsel ölçüsü) sayı olarak verilmemiş.** Rapor yalnız tanımı tekrar ediyor. Denetçi: B'de −0,0547 − (−0,0558) = **+0,001**; A'da +0,0685 − 0,0453 = **+0,023**. B'ye göre sektör bileşimi kanalı pratikte sıfır; A'ya göre ≈ 0,02 log. Plan §2 not (i) (ulusal hızlar Deprem-11'i içerir, θ_W'yi sıfıra çeker) de raporda yok. | Her iki kestirici için fark ve not (i) eklensin; "betimsel" etiketiyle. |
| S3-03 | **P1 (yorum)** | **B'nin negatif işareti "azalma" olarak okunmamalı; etkisiz ama eğilimli gruplarda B beklenen olarak negatiftir (keşifsel, plan dışı denetçi hesabı).** Sıfırdan yeniden kurulan 10.000 plasebo çekilişinde, sahte grubun ön dönem eğilimi e ile: B_imp = −0,0014 − **1,50**·e (r = −0,61); A_imp = 0,0002 + **0,82**·e (r = 0,43). Deprem-11'in e = 0,0536'sında etkisiz bir grubun **beklenen B'si −0,082, beklenen A'sı +0,044**. Eğilimi Deprem-11'inkinden büyük ya da eşit olan 6 çekilişin hepsinde B −0,074…−0,103 (Deprem-11: −0,055), A +0,041…+0,059 (Deprem-11: +0,068). Eğilime göre artıklanmış değerler: A +0,024 (p 0,43), B +0,027 (p 0,41). Okuma: donörlerde 5 noktadan kestirilen göreli eğilimin yalnız ≈ üçte biri (0,82/2,5) 2024–25'e taşınıyor; B bu nedenle eğilimli gruplarda aşırı düzeltiyor, A eksik düzeltiyor. Her iki kestirici de, eğilime koşullandığında, Deprem-11'i etkisiz bir gruptan ayırt edemiyor. **Uyarı:** Deprem-11'in eğilimi plasebo dağılımında z ≈ 3,0'dır; büyük ölçüde gürültü değil yapısal olabilir (plan §11.1: payda kapsamı ≤ ¼'ünü açıklar), yapısal eğilim gürültü eğiliminden daha kalıcı olabilir. Bu yüzden "⅓ kalıcılık" Deprem-11 için bir alt sınır gibi okunmalı; hesap kanıt değil yorum aracıdır. | Makalede kullanılacaksa `docs/sapmalar.md`'ye **keşifsel, sonuç görüldükten sonra** etiketiyle yazılsın; karar tablosunu değiştirmez. |
| S3-04 | P1 (yorum) | **A'nın p = 0,040'ı "etki var" olarak sunulmamalı.** (a) Plan §5: değiştirilebilirlik ön dönemde sağlanmıyor (eğilim %99,94 yüzdelik); (b) önceden belirlenmiş koşullu RI'de A'nın p'si 0,10, aralığı 0'ı içeriyor; (c) A'nın aralığının alt ucu +0,0028'dir: 2022 tabanlı imputasyonda Deprem-11'e özgü doğrusal göreli eğilim δ, θ_T'ye ≈ 2,5·δ yanlılık ekler; **δ ≈ 0,0011 log/yıl** (kestirilen 0,054'ün ≈ %2'si) A'nın aralığını 0'a değdirmeye yeter (denetçi hesabı, plan dışı). (d) A'nın yıllık profili (2023 −0,05; 2024 +0,04; 2025 +0,09; yıllık artış ≈ 0,05) ön dönem eğiliminin (0,054/yıl) sürmesiyle birebir uyumludur. Monte Carlo açısından p sağlamdır (SE ≈ 0,002; eşiğe 5 SE), sorun MC değil varsayımdır. | Özet metni §4'teki gibi. |
| S3-05 | P2 | **Plan §4.1 "iki kestirim arasındaki fark raporlanır" yerine getirilmemiş.** Rapor PPML olay çalışmasını ve imputasyonu ayrı ayrı veriyor ama farkı yazmıyor. Denetçi: θ_T (imputasyon A) 0,0685 vs PPML (β₂₀₂₄+β₂₀₂₅)/2 = 0,0701 → fark −0,0016; yıl bazında 2024 −0,0009, 2025 −0,0023; ön dönem katsayılarında ≤ 0,002. | Tek satır eklensin. |
| S3-06 | P2 | **Plan §5 "il bazında tahminler yalnız betimsel tabloda, küçültme yapılmadan verilir"** — raporda il bazında tablo yok. Plan bunu birincil rapora mı §9'a mı bağladığını açık söylemiyor. | §9 heterojenlik raporunda verilsin; birincil raporda "il bazında tablo §9 raporunda" diye yönlendirme. |
| S3-07 | P2 | **Plan notlarının bir kısmı rapora taşınmamış:** §5 "plasebo 49 kontrolle, gerçek analiz 60 kontrolle"; §8 "`kaza` bildirim değişimine duyarlıdır" ve "ölüm için güç düşük (MDE⁺ ≈ %36)"; §2 θ_W not (ii) (NACE Rev.2.1, inşaat λ'sı 2024'te ≈ %1 aşağı yanlı olabilir). Sayıları değiştirmez; okurun yorumunu etkiler (özellikle `olum` +%16,5 ve `kaza` −%10,5 başlığa çekilmemeli). | Okuma notlarına eklensin. |
| S3-08 | P2 | **`olum` için diğer kestirici B yalnız nokta tahmini (+0,126);** p ve aralık yok çünkü plan §14'te `ik_olum_B.npy` yok. Plan "diğer kestirici de raporlanır" diyor, nokta tahmini bunu karşılıyor sayılabilir. | Tabloya "plasebo dağılımı önceden üretilmedi" notu; şimdi üretmek sapma olur, gerekirse keşifsel etiketle. |
| S3-09 | P2 | **İki farklı "ön dönem eğilimi" sayısı** (0,0538: B'nin tam modeldeki katsayısı, donörlerin sonra yılları dahil; 0,0536: yalnız ön dönem, yüzdeliğin hesaplandığı tanım). İkisi de doğru ve etiketli, ama makalede tek sayı (0,054) ve tanımı yeterli. | Makalede yalnız §5 tanımı (0,0536, %99,94). |
| S3-10 | P2 | **M* = 0 mekanik olarak doğru ama bilgi taşımıyor;** durum 4'te plan "B'nin aralığı ve M*" istiyor, ikisi de var. Ek bağlam: ön dönem yıllık eğimleri 0,044 / 0,090 / 0,007 / 0,089 (2017→19, 19→20, 20→21, 21→22); ardışık farklar ≈ ±0,08, M ızgarasının (≤ 0,02) çok üstünde. Katsayı SE'leri 0,03–0,04 olduğundan bu dalgalanma gürültüyle uyumludur; yani ön dönem verisi doğrusallığı ne doğrular ne reddeder. | Yorumda "B'nin doğrusal dışdeğerleme varsayımı ön dönemden test edilemiyor" denmeli. |
| S3-11 | P2 | Plan §4.2: "C A ile çelişirse ayrıca yazılır." C ile A aynı işarette (C +0,045, p 0,093); işaret çelişkisi yok. Rapor bunu kendisi yazmıyor ama gerekmiyor. | — |

**Kod sadakati (`scripts/tahmin.py`):** dondurma koruması (plan SHA üç kaynakta, panel SHA, 15 plasebo SHA) çalışıyor
ve denetçi tarafından bağımsız doğrulandı; karar fonksiyonu "aralık 0'ı dışlar" ⇔ p ≤ 0,05 (plan §4.2/§5 ile denk);
yüzdelik kesin "<" (bağ yok, ≤ ile aynı); koşullu RI maskesi `cekilisler.npy` satır sırasıyla hizalı (plasebolar aynı
sırayla yeniden üretildiği için kanıtlı); Holm adım-aşağı ve monoton; M* tanımı §7 ile aynı; ikincil kestirici seçimi
§8 tablosuyla aynı; `olum` yıl kümesi 2018 dahil. Plan dışı bir analiz ya da sonradan seçilmiş bir tanım yok.
Sonuç cümlesi ("Ön dönem eğilim varsayımına bağlı, belirsiz") §4.2 durum 4 metniyle harfiyen aynı. Commit
mesajındaki "İkincillerde Holm sonrası anlamlı sonuç yok" doğru (en küçük Holm p 0,308).

## 3. Plana uygunluk özeti (§2–§8)

| Plan maddesi | Raporda | Durum |
|---|---|---|
| §2 θ_T, e^θ − 1, θ_2023 (A ve B), θ_W | var | ✓ |
| §2 θ_T − θ_W | tanım var, sayı yok | **eksik (S3-02)** |
| §4.1 imputasyon–PPML farkı | yok | eksik (S3-05) |
| §4.2 A ve B yan yana, aralık, karar cümlesi, M*, B'nin aralığı | var | ✓ |
| §4.3 C: birim ağırlıkları, etkin N, zaman ağırlıkları | var | ✓ |
| §4.3 C: ağırlıklı ön dönem farkının eğilimi | yok | **eksik (S3-01)** |
| §5 p, aralık, "paralel eğilim altında" etiketi, ön dönem eğilim yüzdeliği | var | ✓ |
| §5 koşullu RI (A, B; 2.963) | var | ✓ |
| §5 kümeli SE olay çalışması | var | ✓ |
| §5 il bazında betimsel tablo | yok | P2 (S3-06) |
| §6 güç hatırlatması | var | ✓ (durum 3 değil, MDE zorunlu değil) |
| §7 Δ^SD tablosu, M ızgarası, M* | var | ✓ |
| §8 Holm m = 4, kestirici seçimi, diğer kestirici, notlar | sayılar var; notların bir kısmı yok | P2 (S3-07, S3-08) |

## 4. Yorum riskleri ve önerilen özet metni

**Riskler.** (1) A'nın p = 0,040'ı tek başına "artış" diye sunmak: karar kuralı bunu yasaklıyor, değiştirilebilirlik
bozuk, koşullu RI p = 0,10, aralık alt ucu 0,003 (S3-04). (2) B'nin −%5,3'ünü "azalma" ya da "yeniden yapım güvenliği
iyileştirdi" diye sunmak: B'nin aralığı 0'ı içeriyor ve eğilimli etkisiz gruplarda B beklenen olarak ≈ −0,08
(S3-03). (3) Ön dönem olay çalışması katsayıları (2017 −0,27 → 2021 −0,09 → 2022 0) A'nın paralel eğilim varsayımını
açıkça zayıflatır; A'nın 2023–25 profili bu eğilimin devamı gibi görünür. (4) B, 5 ön dönem noktasından kestirilen
doğrusal eğilimin 2,5 yıl ileriye aynen sürdüğünü varsayar; ön dönem dalgalanması gürültüyle uyumlu olduğundan bu
varsayım veriden sınanamaz (S3-10), donör deneyimi ise eğilimlerin kısmen söndüğünü gösterir (S3-03). (5) C'yi
bağımsız destek gibi sunmak (corr(A, C) = 0,89; C'nin ağırlıklı ön farkı da 0,028/yıl eğilimli, S3-01). (6) İkincilleri
(`olum` +%16,5, `kaza` −%10,5) başlığa taşımak: Holm p ≥ 0,31.

**Önerilen özet metni (makale özeti için, 7 cümle):**

> Deprem-11 illerinde 2024–2025'te ciddi iş kazası hızının deprem olmasaydı beklenecek düzeye göre nasıl değiştiğini,
> tahminden önce dondurulmuş bir planda belirlenen iki karşı-olgusal kestiriciyle ölçtük. Deprem-11 ile karşılaştırma
> illeri arasındaki 2022 farkının sürdüğünü varsayan kestirici %7,1'lik bir artış verdi (log +0,068; %95 RI aralığı
> +0,003…+0,124); ancak bu illerde ciddi kaza hızı depremden önce de karşılaştırma illerine göre yılda yaklaşık %5,5
> daha hızlı artıyordu ve bu eğilim rastgele seçilmiş 11'li il gruplarının %99,9'undan büyüktü, bu nedenle bu
> kestiricinin dayandığı paralel eğilim varsayımı desteklenmiyor. Deprem öncesi eğilimin doğrusal olarak sürdüğünü
> varsayan kestirici ise %5,3'lük bir azalma verdi (log −0,055; −0,118…+0,037). İki kestirici farklı işaret
> verdiğinden önceden belirlenmiş karar kuralına göre sonuç, ön dönem eğilim varsayımına bağlı ve belirsizdir: veriler,
> yeniden yapımın ciddi iş kazası hızını artırdığını da azalttığını da güvenilir biçimde göstermiyor. Sonucun yönü,
> deprem öncesi göreli artışın 2023 sonrasında sürüp sürmediğine bağlıdır ve beş ön dönem yılı bu soruyu yanıtlamaya
> yetmez. Tasarım, %12'nin altındaki artışları %80 güçle saptayamaz; ölüm, tüm kazalar, iş göremezlik günü ve sektör
> bileşimi sabit tutulmuş ciddi kaza hızı için de çoklu test düzeltmesinden sonra anlamlı bir değişim bulunmadı.

(Not: "veriler … göstermiyor" cümlesi, "etki yok" demez; MDE ve iki yönlü belirsizlik birlikte verildiği için
aşırıya kaçmaz. Sektör bileşimi cümlesi, θ_T − θ_W ≈ 0 (B) raporlanmadan özete konmamalı — S3-02.)

**Yorumu en çok netleştirecek ek analizler (planda olanlar, öncelik sırasıyla):**

1. **§10.3 aktif 4/1-a paydası.** A ile B'nin ayrışmasının kaynağı Deprem-11'e özgü ön dönem eğilimi; §11.1'e göre
   bunun ≤ ¼'ü payda kapsamından (stajyer/çırak payı %12,8 → %21,4) gelebilir. Bu paydayla eğilim küçülürse A ve B
   yakınsar; yakınsamazsa belirsizlik payda kaynaklı değildir. Ön dönem 2019–2022 (4 nokta) olduğundan B daha
   gürültülü olacak; bu önceden yazılmalı.
2. **§10.2 leave-one-out (Elazığ ve Hatay adlandırılmış).** Ön dönem eğiliminin ve A–B ayrışmasının tek bir ilden
   (ör. Elazığ 2020 Sivrice depremi) gelip gelmediğini gösterir; eğilim bir ilde toplanıyorsa A'nın paralel eğilim
   sorunu yerelleşir.
3. **§9 Ağır-4 / Orta-4 / Hafif-3.** Yeniden yapım mekanizması doğruysa etki Ağır-4'te en büyük olmalı; katman içi
   karşılaştırma ortak bir Deprem-11 eğilimini kısmen farklar. Her katmanın kendi ön dönem eğilimi de verilmeli
   (katmanlar farklı eğilimdeyse bu avantaj kaybolur). Güç düşük (MDE 0,14–0,20), sonuç keşifseldir; doz `insaat_payi`
   ve sigortalı değişimiyle iç içe (§9).
4. §10.4 (2025 hariç) yeni bilgi vermez: θ_2024 zaten raporda (A +0,043, B −0,053), ayrışma sürüyor. §10.8 (A0,
   ön dönem ortalaması tabanı) A'yı eğilim yönünde daha da yukarı iter; ayrışmayı açıklamaz.

Plan dışı (yalnız keşifsel, `docs/sapmalar.md` kaydıyla): S3-03'teki "eğilime koşullu plasebo kalibrasyonu", iki
kestiricinin de eğilime koşullandığında Deprem-11'i etkisiz bir gruptan ayıramadığını tek sayıyla gösterir; tartışma
bölümünde "eğilimin kalıcılığına dair donör deneyimi" olarak kullanılabilir, karar kuralının yerine geçmez.

## 5. Tekrarlanabilirlik notu

Denetçi betikleri depo dışında tutuldu (üç betik: nokta tahminleri statsmodels GLM ile; çıkarım; 9 plasebo
dağılımının ve ön dönem eğilim dağılımının 10.000 çekilişle bağımsız IRLS ile yeniden kurulması, 18 süreç, ≈ 19 dk).
C (SDID) ağırlıkları yeniden optimize edilmedi; yalnız rapordaki ω ve λ ile τ yeniden hesaplandı.

Denetim, commit `62c8999` içeriğine göredir. Denetim sırasında çalışma ağacında paralel bir işin commit edilmemiş
değişiklikleri görüldü (`src/deprem_isg/tahmin.py`'ye il başına θ_i çıktısı, `docs/sapmalar.md` #1–#3,
`scripts/saglamlik.py`); denetçi kodu bunları kullanmadı, bu denetim onları kapsamaz. Sapma #3 (il başına θ_i)
S3-06'yı karşılamaya yöneliktir; θ_T'yi değiştirmediği iddiası bu turda sınanmadı. Statsmodels ve elle IRLS
birincil θ_T'de 10⁻¹⁴ düzeyinde aynı.
