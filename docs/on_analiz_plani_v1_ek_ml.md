# Ön-analiz planı v1 — ML eki: makine öğrenmesi karşı-olgusalı

> **Durum:** DONDURULDU (2026-12-22), Deprem-11'in ML karşı-olgusal tahmini hesaplanmadan önce; SHA-256
> (`docs/on_analiz_plani_v1_ek_ml.sha256`) ve git etiketiyle (`plan-v1-ek-ml`) dondurulur. Ana plan:
> `docs/on_analiz_plani_v1.md` (etiket `plan-v1`); bu ek onu değiştirmez.

## 0. Beyan ve gerekçe

- Bu ek, ana planın dondurulmasından ve birincil sonuçların (`reports/sonuc_birincil.md`, A ∧ B durum 4), heterojenlik
  ve sağlamlık sonuçlarının (`reports/sonuc_saglamlik.md`) **görülmesinden sonra** yazılmıştır. Gerekçe: proje bir
  makine öğrenmesi projesidir (kullanıcı kararı, 2026-12-22) ve birincil sonucun belirsizliği tek bir soruya
  indirgenmektedir: Deprem-11'in deprem öncesi göreli artış eğilimi 2024–25'te sürer miydi? A bunun sürmediğini,
  B doğrusal olarak sürdüğünü varsayar. ML karşı-olgusalı bu soruyu varsayım yerine **tedavi görmemiş illerin
  deneyiminden öğrenir**.
- Bu nedenle ML sonucu **birincil karar kuralını değiştirmez**; "sonuç görüldükten sonra önceden belirlenmiş ek
  analiz" olarak raporlanır. Kör kural: bu ek dondurulmadan Deprem-11'in 2023 sonrası ML tahmini hesaplanmaz.
  Dondurma öncesi yapılan her hesap yalnız Donör-60 verisini ya da 2022'ye kadarki veriyi kullanır
  (`reports/ml_kor_tanilar.md`).

## 1. Tahmin hedefi

Birincil θ_T ile aynı ölçek: θ_k = log(Σ_{i∈D11} y_ik / Σ_{i∈D11} μ̂_ik), θ_T = (θ_2024 + θ_2025)/2, `kaza_g5p`.
μ̂_ik = sigortalı_ik · hız_i,2022 · exp(ŷ_ik) / 10⁵; ŷ_ik, ilin 2022'ye göre log ciddi kaza hızı değişiminin ML tahmini.

## 2. Öğrenme düzeni (`src/deprem_isg/ml.py`)

- **Eğitim kümesi:** Donör-60 (plasebo çekilişlerinde sahte tedavi dışındaki 49 donör). Her hedef yıl (2024, 2025)
  için ayrı model. Örnek ağırlığı: 2022 zorunlu sigortalı.
- **Hedef:** y_ik = log hız_ik − log hız_i,2022.
- **Özellikler (yalnız 2022 ve öncesi; 2018 hariç; tedaviden etkilenen değişken yok):** 2022 log ciddi kaza hızı;
  2017, 2019–2022 log hız eğimi; ön dönem ortalamasından fark; son yıllık değişim; tüm kazalar için 2022 düzeyi ve
  eğim; ön dönem toplam ölüm hızı; 2022 inşaat payı ve 2017→2022 değişimi; 2022 log sigortalı ve 2017–2022 yıllık
  büyüme; sigortalı/nüfus; log kişi başı GSYH (SGP); stajyer + çırak / zorunlu (Tablo 1.7); madencilik, imalat,
  ulaştırma sigortalı payları (Tablo 1.11). 17 özellik.
- **Öğreniciler (hiperparametreler sabit):** (i) `ortalama`: donörlerin ağırlıklı ortalama değişimi (A'nın ML
  karşılığı); (ii) Ridge (standartlaştırılmış; α iç GCV ile 10⁻³–10³); (iii) Lasso (α iç 5 katlı CV ile
  10⁻⁴–1); (iv) rastgele orman (300 ağaç, yaprak ≥ 5, özellik oranı 0,5); (v) gradyan artırma (300 ağaç,
  öğrenme hızı 0,02, derinlik 2, alt örnekleme 0,7, yaprak ≥ 5). Tohum 20230206.
- **Birincil ML öğrenicisi:** yalnız Donör-60'ta ağırlıklı birini-dışarıda-bırak çapraz doğrulama (LOO-CV) hatası en
  düşük olan. Seçim dondurmadan önce yapıldı: **rastgele orman** (§6).

## 3. Çıkarım

- Randomizasyon çıkarımı ana planla aynı kurallarla (§5): Deprem-11 plasebolardan çıkarılır; her çekilişte 11 sahte
  tedavi ili dışarıda bırakılır, model kalan 49 donörle **yeniden eğitilir**, sahte grup için θ hesaplanır.
  Çekilişler ana analizdekilerle aynıdır (`cekilisler.npy` ilk satırları): birincil ML öğrenicisi için 5.000, diğerleri
  için 1.000 çekiliş. p (asimetrik) ve %95 aralık (sıra istatistikleri) ana planın formülleriyle.
- Dağılımlar dondurmadan önce üretilir; SHA'ları §7'de. Tahmin betiği (`scripts/ml_karsi_olgusal.py --tahmin`) bu
  ekin SHA'sı ya da dağılımlardan biri tutmazsa çalışmayı reddeder.

## 4. Tanılar (dondurma öncesi, kör) — sonuçları §6

1. Öğrenici seçimi ve güç (Donör-60).
2. Eğilim kalıcılığı: donörlerde hedef değişimin ön dönem eğimine ağırlıklı regresyonu.
3. ML zamanda plasebosu: taban 2020, ön 2017/2019/2020, sahte sonra 2021–22; donörlerle eğitilen modelin Deprem-11'in
   tedavi öncesi değişimini tahmin hatası.

## 5. Raporlama ve yorum kuralı

- Ana tabloda birincil ML öğrenicisinin θ_T'si, RI aralığı ve p'si; diğer öğreniciler ikincil tabloda.
- Cümle: p ≤ 0,05 ise "ML karşı-olgusalına göre ciddi kaza hızında artış/azalış var", değilse "ML karşı-olgusalına
  göre etki saptanamadı". Bu cümle birincil karar tablosunun (A ∧ B) yerine geçmez; makalede ikisi birlikte verilir.
- ML zamanda plasebosunda birincil öğrenicinin Deprem-11 sahte θ'sının RI p'si ≤ 0,05 ise ML sonucu "Deprem-11'e özgü
  eğilimi öğrenemeyen karşı-olgusal" olarak etiketlenir. Dondurma öncesi değer p = 0,19 (etiket gerekmez); ancak sahte
  θ'nın büyüklüğü (+0,068) ve corr(orman, A) = 0,97 her durumda sonucun yanında yazılır (§6.3–6.4).
- İl bazında ML tahminleri betimseldir.

## 6. Dondurma öncesi tanı sonuçları

Kaynak: `reports/ml_kor_tanilar.md` (yalnız Donör-60 ya da ≤ 2022 verisi).

**6.1 Öğrenici seçimi ve güç.**

| Öğrenici | LOO-CV MSE | RMSE | Plasebo çekilişi | Plasebo SD | MDE⁺ | MDE⁻ |
|---|---|---|---|---|---|---|
| ortalama | 0,00641 | 0,0800 | 1000 | 0,030 | 0,083 | 0,080 |
| ridge | 0,01127 | 0,1062 | 1000 | 0,051 | 0,133 | 0,154 |
| lasso | 0,00654 | 0,0809 | 1000 | 0,030 | 0,087 | 0,080 |
| orman **(seçilen)** | 0,00622 | 0,0789 | 5000 | 0,030 | 0,087 | 0,080 |
| gbm | 0,00763 | 0,0874 | 1000 | 0,032 | 0,099 | 0,083 |

Öğreniciler donörlerde ağırlıklı ortalama değişimi ancak çok az geçebiliyor; rastgele orman en düşük CV hatasıyla
seçildi. Birincil ML MDE⁺ = 0,087 (%9,1).

**6.2 Eğilim kalıcılığı (donör).** Hedef değişimin ön dönem eğimine regresyonu b(2024) = 0,296, b(2025) = 0,046
(tam doğrusal kalıcılıkta 2 ve 3). Tedavi görmemiş illerde ön dönem eğilimi 2024–25'e büyük ölçüde taşınmıyor.

**6.3 ML'in A ve B ile ilişkisi (donör plasebosu, 5.000 çekiliş).** corr(orman, A) = 0,97; corr(orman, B) = 0,31;
corr(orman, ortalama) = 0,98. Önceden bilinen sonuç: ML karşı-olgusalı, donör deneyiminden "eğilim büyük ölçüde
sürmez" sonucunu öğrendiği için A'ya çok yakın olacaktır; **A'dan bağımsız bir kanıt değildir.** Katkısı, A'nın
eğilimsizlik varsayımının tedavi görmemiş illerin davranışından veriyle öğrenilmiş karşılığı olmasıdır.

**6.4 ML zamanda plasebosu (ref 2020, sahte sonra 2021–22).**

| Öğrenici | Deprem-11 sahte θ | RI p (1000 çekiliş) | Yüzdelik |
|---|---|---|---|
| ortalama | +0,068 | 0,3377 | 83,2 |
| ridge | +0,030 | — | — |
| lasso | +0,069 | — | — |
| orman | +0,068 | 0,1918 | 90,5 |
| gbm | +0,055 | — | — |

Donörlerle eğitilen model Deprem-11'in tedavi öncesi 2021–22 değişimini +0,068 log kaçırıyor (yüzdelik %90,5, p 0,19).
Bu, %5 düzeyinde uç değil; ancak büyüklüğü A'nın birincil tahminine (+0,068) eşittir. Yani ML de Deprem-11'e özgü
ön dönem artışını öğrenemez; Deprem-11'in eğilimi yapısal ve kalıcıysa ML karşı-olgusalı A gibi yukarı yanlıdır.

## 7. Dağılım SHA-256

- `plasebo_gbm.npy`: `3f5e0ba83f94fa91edd99f0afe7da0a59ab6c4688d15346899f3a0236939c28b`
- `plasebo_lasso.npy`: `dc8f02ab415eda4b6600fc957d96faee6879d530ea70940e323f5ed519d2254c`
- `plasebo_orman.npy`: `3f0fe65a72a330ff9c7e159a4561960cdbbbe2ce5196b319195a41c7f7dc884a`
- `plasebo_ortalama.npy`: `b525ff70f1372981b8420bc2adae359b68e256688114b227f48bdb885b366e5a`
- `plasebo_ridge.npy`: `3cb61c1473e4989cb031e3db5e668c1320015af8526037d7a033febc1b5cd0a8`
- `zp_plasebo_orman.npy`: `4bf14e3bf2ce957070f63b5c68345d814aecf7734672427dbb92a5ed9783f46a`
- `zp_plasebo_ortalama.npy`: `301a81aa7a4a392676f6ebc8cadfaa8bdadaede86b9de437389bddd153018699`
