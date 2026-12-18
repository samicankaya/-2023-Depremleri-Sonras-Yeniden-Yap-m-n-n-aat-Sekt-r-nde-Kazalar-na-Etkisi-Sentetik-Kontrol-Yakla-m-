# Ön-analiz planı (pre-analysis plan) — TASLAK v0.1

> **Durum:** taslak (2026-12-18). Denetim tur 2'den geçtikten ve kullanıcı onayından sonra, **ilk etki tahmininden
> önce** tarih ve SHA-256 ile dondurulacak (`docs/on_analiz_plani_v1.md` + git etiketi). Dondurulduktan sonraki her
> değişiklik "sapma" bölümüne gerekçesiyle yazılır.

**Başlık.** Enkazdan Sonra: 6 Şubat 2023 Depremleri Sonrası Yeniden Yapımın Ciddi İş Kazalarına Etkisi —
Sentetik Fark-içinde-Farklar ve Poisson Olay Çalışması

## 0. Beyan: veriye erişim ve görülmüş sonuçlar

Bu plan veriler toplandıktan ve betimsel olarak incelendikten **sonra** yazılmıştır. Planı yazanların gördüğü
sonuçlar: `reports/veri_kalite_raporu.md` (grup ortalamaları), `reviews/tur1_nedensel.md` ve
`reviews/tur1_hakem.md`. Bu raporlarda `kaza`, `kaza_g5p` ve `olum` için ön dönem olay çalışması katsayıları ile
ölüm için 2024–25 Poisson tahminleri raporlanmıştır. Bu nedenle plan bir "ön-kayıt" değil, **tahmin öncesi
dondurulmuş analiz planıdır**; okur buna göre değerlendirmelidir.

## 1. Kararlar (kullanıcı, 2026-12-18)

| Karar | Seçim | Not |
|---|---|---|
| Tedavi grubu | **Deprem-11** (`deprem11`): Adana, Adıyaman, Diyarbakır, Elazığ, Gaziantep, Hatay, Kahramanmaraş, Kilis, Malatya, Osmaniye, Şanlıurfa | Resmî OHAL-10 (CK 6785; Elazığ yok) sağlamlık analizi |
| Birincil sonuç | **Ciddi iş kazası** `kaza_g5p` (5+ gün iş göremezlik) | 2018 kayıt kırılması nedeniyle 2018 dışlanır |
| Yöntem / başlık | Poisson olay çalışması + sentetik fark-içinde-farklar (SDID) | İl bazlı klasik SCM yalnız betimsel |
| SGK özel veri talebi | Kullanıcı yayımlanmamış tabloları edinmeye çalışacak | Gelirse §9'daki ek analizler; gelmezse plan değişmez |

## 2. Araştırma sorusu ve tahmin hedefleri

Deprem-11 illerinde 2024–2025 yıllarında ciddi iş kazası hızı, deprem olmasaydı gözlenecek düzeye göre ne kadar
değişti?

- **θ_T (birincil, toplam etki):** Deprem-11 için 2024–2025 ortalaması, log ölçekte
  `E[log λ(1)] − E[log λ(0)]`; raporlanan ölçek `e^θ − 1`. Sektör bileşimindeki değişim (inşaat payının artışı)
  **dahildir**: yeniden yapımın iş gücünü daha riskli sektörlere kaydırması etkinin parçası sayılır.
- **θ_W (anahtar ikincil, sektör içi risk etkisi):** aynı model, offset beklenen kaza sayısı
  `E_std = Σ_s sigortalı_{i,s,t} × ulusal hız_{s,t}` ile (en az inşaat / diğer; ulusal sektör hızları SGK NACE
  tablolarından). θ_T − θ_W, kompozisyon kanalının betimsel ölçüsüdür.
- **θ_2023 (akut faz):** ayrı raporlanır, birincil hipoteze girmez (deprem anı ve bildirim kesintisi).

## 3. Veri

- Panel: `data/processed/panel_il_yil.csv`, hattın dondurulma anındaki SHA-256'sı plana yazılır.
- Dönem: **ön 2017–2022 (2018 hariç → 5 yıl)**, akut 2023, **sonra 2024–2025**. 2016 yalnız sağlamlıkta.
- Payda: `sigortali` (zorunlu 4/1-a, Aralık; 2025 yıllığı Tablo 1.10 revize serisi).
- Donör havuzu (**Donör-60**): Deprem-11 ve birinci halka komşular (`komsu1`: Batman, Bingöl, Erzincan, Kayseri,
  Mardin, Mersin, Muş, Niğde, Sivas, Tunceli) dışındaki 60 il. Kura konutu alan 4 komşu il bu sayede donörde değil.

## 4. Birincil model

Poisson sabit etkiler olay çalışması (PPML):

`kaza_g5p_it ~ Poisson(exp(α_i + γ_t + Σ_k β_k · 1[deprem11_i] · 1[t = k] + log sigortali_it))`,
k ∈ {2017, 2019, 2020, 2021, 2023, 2024, 2025}, referans yıl 2022.

- θ_T = (β_2024 + β_2025)/2.
- **Ön dönem eğilimi (bilinen risk).** Tur 1 denetiminde `kaza_g5p`'nin Deprem-11 ile donörler arasında ön dönemde
  yakınsadığı görüldü (eğilim eklenince işaret değişiyor). Bu nedenle **önceden belirlenmiş** üç tahmin birlikte
  raporlanır ve yorum kuralı şimdiden sabitlenir:
  1. **A — eğilimsiz** (yukarıdaki model);
  2. **B — doğrusal eğilim düzeltmeli:** Deprem-11'e özgü doğrusal eğilim yalnız ön dönemde (2017–2022) tahmin
     edilip sonrasına uzatılır;
  3. **C — SDID** (Arkhangelsky vd. 2021): log `kaza_g5p_100k`, Deprem-11 birlikte, Donör-60; birim ve zaman
     ağırlıkları ön dönemden.
  - **Yorum kuralı:** A, B ve C aynı işaretteyse ve her birinin RI güven aralığı 0'ı dışlıyorsa "etki var" denir.
    İşaretler ayrışırsa sonuç **"ön dönem eğilim varsayımına bağlı, belirsiz"** olarak raporlanır; tek bir tahmin
    seçilmez. Ek olarak Rambachan–Roth (2023) göreli büyüklük sınırları (M̄ ∈ {0,5; 1; 2}) verilir.

## 5. Çıkarım

- **Randomizasyon çıkarımı (birincil):** Donör-60'tan rastgele 11'li gruplar "tedavi" sayılır, aynı model kurulur;
  10.000 çekiliş, tohum `20230206`, iki yönlü p ve test tersine çevrilerek güven aralığı.
- Destekleyici: il kümeli SE (11 küme; aşağı yanlı olduğu belirtilir), Conley–Taber.
- İl bazında anlamlılık testi yapılmaz; il etkileri yalnız betimsel (küçültülmüş tahmin).
- **Güç:** hedef MDE dondurma öncesi Donör-60 plasebo dağılımından hesaplanıp buraya yazılır (`kaza_g5p` sayımları
  ölümden çok büyük olduğu için ölümdeki ≈%19'dan küçük beklenir).

## 6. İkincil sonuçlar (Holm düzeltmesi, aile = 4)

1. `olum` (ölümlü iş kazası) — aynı model, ön dönem 2017–2022 (2018 dahil).
2. `kaza` (tüm kazalar) — bildirim değişimine duyarlı; A ve B birlikte.
3. `gig_gun` / `kaza` (ağırlık) — 2018 hariç.
4. θ_W (`kaza_g5p`, sektör içi).

## 7. Heterojenlik (önceden belirlenmiş, keşifsel)

- Hasar katmanları: **Ağır-4** (Hatay, Kahramanmaraş, Adıyaman, Malatya) / Orta / Hafif — tanım `hasar_agir_1000`
  tertillerine göre dondurma anında sabitlenir.
- Sürekli doz `kura_konut_1000`: yalnız keşifsel; doz ile inşaat payı ve sigortalı değişimi güçlü ilişkili
  (ρ_s ≈ 0,84–0,93), nedensel doz-yanıt iddiası kurulmaz.

## 8. Önceden belirlenmiş sağlamlık analizleri

1. Tedavi = **OHAL-10** (Elazığ hariç; Elazığ donöre de alınmaz).
2. Elazığ ve Malatya hariç (2020 Sivrice depremi ön dönemi etkiler).
3. Payda: nüfus; aktif 4/1-a (2019–2025, Tablo 1.7); sabit 2022 paydası; offset yerine log(sigortalı) kontrolü.
4. 2025 hariç (NACE Rev.2.1 geçişi; `nace_rev_b1`).
5. Donör: komşular dahil; göç şoku en büyük 10 il hariç; İstanbul hariç; leave-one-out.
6. 2016 dahil (revize payda ile) ön dönem.
7. θ_W için ulusal sektör hızı oranı (RR) duyarlılığı.

## 9. SGK'dan ek veri gelirse

- **İl × ay:** 2023'ü Şubat (akut) ve Mart–Aralık olarak ayırıp 2023 sonrası aylarını sonuç dönemine eklemek.
- **İl × sektör kaza:** inşaat sektörü ciddi kaza hızı ayrı sonuç olarak (başlıktaki "inşaat" iddiası doğrudan).
- Bu analizler **ek** olarak raporlanır, birincil hipotezi değiştirmez.

## 10. Bilinen sınırlılıklar

- İl × sektör kaza verisi yayımlanmadığı için inşaat kanalı yalnız θ_T − θ_W ile dolaylı ölçülür.
- 2023 EYT düzenlemesi sigortalı paydasını iller arasında farklı oranda düşürdü.
- `kaza_g5p` ön dönem eğilimi (§4); 2018 kayıt kırılması.
- Pay (kaza) stajyer/çırak içerebilir, payda (zorunlu) içermez (doğrulanamadı).

## 11. Sapmalar

_Dondurmadan sonra doldurulur._
