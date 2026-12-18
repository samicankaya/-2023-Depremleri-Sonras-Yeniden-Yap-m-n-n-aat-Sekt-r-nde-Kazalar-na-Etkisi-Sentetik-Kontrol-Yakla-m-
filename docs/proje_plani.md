> **Güncelleme 2026-12-18 (denetim tur 1 sonrası kararlar):** tedavi grubu Deprem-11; birincil sonuç ciddi iş kazası
> (`kaza_g5p`, 2018 hariç); yöntem Poisson olay çalışması + SDID (il bazlı klasik SCM yalnız betimsel); başlık
> "…Ciddi İş Kazalarına Etkisi — Sentetik Fark-içinde-Farklar ve Poisson Olay Çalışması". Bağlayıcı analiz planı
> `docs/on_analiz_plani.md`'dir; aşağıdaki §4 ve §6 ile çelişirse o geçerlidir.

> Bu dosya projenin çalışma planıdır; ilerledikçe güncellenir. Veri hattının güncel durumu için `DURUM.md` ve `reports/veri_kalite_raporu.md`.

# Proje Planı — 2023 Depremi Sonrası Yeniden Yapımın İş Güvenliği Maliyeti

> Oluşturma: 2026-12-09 · Durum: **fikir seçildi, veri toplama başlamadı**
> Sonraki oturumda: bu dosyayı oku → "Faz 0" kontrol listesinden devam et.

---

## 1. Tek cümle

6 Şubat 2023 depremi sonrası deprem bölgesindeki yoğun inşaat/yeniden yapım faaliyetinin, bölgedeki **inşaat sektörü iş kazası ve ölüm oranlarını** ne kadar artırdığını, "deprem olmasaydı" karşı-olgusal senaryosuyla (sentetik kontrol) nedensel olarak ölçmek.

## 2. Araştırma soruları

1. **AS1 (ana):** Deprem bölgesi illerinde 2023–2024 inşaat (NACE 41–43) kaza oranı, sentetik kontrole göre ne kadar arttı?
2. **AS2 (ağırlık):** Artış yalnızca sıklıkta mı, yoksa ölüm / sürekli iş göremezlik payında (ağırlık) da var mı?
3. **AS3 (heterojenlik):** Etki, hasar düzeyi yüksek illerde (Hatay, Kahramanmaraş, Adıyaman, Malatya) daha mı büyük? Doz-yanıt ilişkisi var mı?
4. **AS4 (yayılma):** Bölgeye işçi gönderen komşu illerde etki var mı (spillover)? → donör havuzundan çıkarma kararı.
5. **AS5 (diğer sektörler):** Yan sektörlerde (inşaat malzemesi imalatı, nakliye, enkaz kaldırma/atık — NACE 23, 49, 38–39) etki var mı?

## 3. Hipotezler

- **H1:** Bölgede inşaat kaza oranı, karşı-olgusala göre anlamlı biçimde yüksek.
- **H2:** Ağırlık (ölüm + sürekli iş göremezlik payı) da yüksek — aceleci, kayıt dışı, deneyimsiz işgücü etkisi.
- **H0'a dikkat:** Sigortalı sayısındaki ani değişim (göç, yerinden edilme, bölgeye gelen işçi) oranın **paydasını** bozabilir; "artış" payda kaymasından gelebilir → duyarlılık analizleri şart (bkz. §7).

## 4. Tedavi ve kontrol tanımı

- **Tedavi grubu (11 il, OHAL kapsamı):** Kahramanmaraş, Hatay, Adıyaman, Malatya, Gaziantep, Osmaniye, Kilis, Diyarbakır, Şanlıurfa, Adana, Elazığ.
  - Alt grup: ağır hasarlı 4–6 il (hasar verisiyle belirlenecek).
- **Tedavi zamanı:** 2023 (deprem Şubat başı → yılın ~%90'ı tedavi sonrası; 2023 "kısmi tedavi yılı" olarak işaretlenecek).
- **Ön dönem:** 2016–2022 (7 yıl). 2020 COVID yılı → tüm illere ortak şok, ayrıca kontrol edilecek.
- **Son dönem:** 2023–2024 (+ 2025 verisi yayımlandıysa ekle → 3 yıl).
- **Donör havuzu:** kalan 70 il; **çıkarılacaklar:** komşu/işçi gönderen iller (spillover şüphesi), ön dönemde kendi büyük şokunu yaşamış iller (gerekçeyle listelenecek).

## 5. Veri

### 5.1 Ana veri (SGK İstatistik Yıllıkları)
| Değişken | Kırılım | Not |
|---|---|---|
| İş kazası sayısı | il × NACE (2 hane veya sektör grubu) × yıl | **İl×sektör çapraz tablosu var mı? → Faaliyet 0'ın 1. maddesi** |
| Ölümlü kaza | il × (sektör) × yıl | |
| Sürekli iş göremezlik | il × (sektör) × yıl | |
| Geçici iş göremezlik gün | il × (sektör) × yıl | |
| 4/a sigortalı sayısı | il × NACE × yıl | Oranın paydası |

**Yedek plan:** İl×sektör kazası yoksa → (a) il toplam kaza oranı + il inşaat sigortalı payı ile analiz; (b) SGK'dan bilgi edinme başvurusu (CİMER / 4982 sayılı Kanun) ile il×NACE tablosu talebi.

### 5.2 Dış veri (eşleştirici değişkenler ve duyarlılık)
- **TÜİK Yapı İzin İstatistikleri** (il × yıl, m² ve bina sayısı) → inşaat faaliyeti yoğunluğu; alternatif payda.
- **AFAD / ÇŞB hasar tespit** (il bazında yıkık/ağır hasarlı bina sayısı) → doz değişkeni.
- **TÜİK il nüfusu, iç göç istatistikleri** → payda kayması kontrolü.
- **TÜİK İBBS-2 kayıt dışı istihdam** (bölge düzeyi) → eşleştirme değişkeni.
- **İSİG Meclisi yıllık ölüm raporları** (il/sektör) → SGK dışı bağımsız ölüm sayısıyla çapraz doğrulama (yöntem farkı not edilecek).
- (Opsiyonel) TOKİ deprem konutu ihale/teslim sayıları.

> Tüm kaynakların il kırılımı ve yıl kapsamı **indirmeden önce doğrulanacak**. Erişilemeyen kaynak "doğrulanamadı" diye not edilir, varsayılmaz.

## 6. Yöntem

### 6.1 Ana model: Sentetik Kontrol (SCM)
- Her tedavi ili (ve havuzlanmış bölge) için donör illerin ağırlıklı kombinasyonu; ağırlıklar ön dönem inşaat kaza oranı + eşleştiriciler (inşaat sigortalı payı, yapı izni/kişi, kayıt dışılık, sanayi payı) üzerinden.
- Ön dönem uyumu: RMSPE raporlanır; kötü uyumlu iller ayrı işaretlenir.
- **Çıkarım:** placebo-in-space (her donör ili sahte tedavi), RMSPE oranı ile permütasyon p-değeri; placebo-in-time (sahte tedavi yılı 2019).

### 6.2 Tamamlayıcı modeller
- **Synthetic Difference-in-Differences (SDID, Arkhangelsky vd. 2021)** → SCM + DiD'nin sağlam birleşimi; ana tahmin karşılaştırması.
- **Event-study DiD** (il ve yıl sabit etkili Poisson, offset = log sigortalı) → yıl yıl etki grafiği, ön dönem paralel eğilim testi. Tek tedavi zamanı olduğu için klasik event-study yeterli (kademeli DiD gerekmez).
- **Augmented SCM** (Ben-Michael vd.) → ön dönem uyumu zayıf illerde yanlılık düzeltmesi.
- **ML karşı-olgusal (ders/ML bileşeni):** Donör illerde eğitilen LightGBM / Gaussian Process ile tedavi illerinin 2023–24 değerini tahmin etme (yalnız ön dönem + donörlerden öğrenen "tahmin tabanlı" SCM). Sonuç SCM/SDID ile kıyaslanır → yöntemler arası tutarlılık tablosu.

### 6.3 Doz-yanıt (AS3)
- Tedavi illerinde etki büyüklüğü ~ hasar oranı (yıkık bina / toplam bina) regresyonu; 11 gözlem → betimsel + bootstrap aralık.

## 7. Sağlamlık / duyarlılık listesi

- [ ] Payda = sigortalı yerine **yapı izni m²** ile oran
- [ ] Payda = **il nüfusu** ile oran
- [ ] 2023'ü dışarıda bırak, yalnız 2024(+2025)
- [ ] COVID 2020'yi ön dönemden çıkar
- [ ] Donör havuzundan komşu illeri çıkar / dahil et
- [ ] Leave-one-out: her bir donör ili çıkarıp tahmini yeniden hesapla
- [ ] Sonuç değişkeni: sıklık, ölüm oranı, ağırlık oranı ayrı ayrı
- [ ] Yan sektörler (AS5) için aynı analiz
- [ ] Eksik bildirim: bölgede bildirim davranışı değişmiş olabilir (kayıt dışı inşaat artışı → kayıtlı kaza düşük görünebilir) → **etki alt sınır olarak yorumlanabilir**, raporda tartışılacak

## 8. Riskler ve önlemler

| Risk | Etki | Önlem |
|---|---|---|
| Yıllıkta il×sektör kazası yok | Proje çekirdeği zayıflar | Yedek plan §5.1; bilgi edinme başvurusu erken yapılmalı |
| Sadece 2 son dönem yılı | Düşük güç | 2025 verisini bekle/ekle; havuzlanmış bölge tahmini |
| Payda kayması (göç) | Sahte etki | §7 alternatif paydalar |
| Kayıt dışı işçilik | Etki eksik ölçülür | Alt sınır yorumu; İSİG çapraz kontrolü |
| Spillover (komşu iller) | Kontrol grubu kirlenir | Donör havuzu kısıtlaması + duyarlılık |
| Küçük il-sektör hücreleri (Kilis vb.) | Gürültülü oran | Poisson modelleri, havuzlanmış tahmin, küçük illeri ayrı raporla |

## 9. Yol haritası

### Faz 0 bulgusu (2026-12-18) — 2023 yıllığı incelendi
Kaynak: SGK 2023 yıllığı zip dosyası (SGK Yıllık 2023, Bölüm 1, 2, 3-1, 3-2, 4).
- **İl × sektör iş kazası tablosu YOK.** İl tabloları yalnız il × cinsiyet: 3.1.4 (kaza), 3.1.5 (ölüm), 3.1.6 (geçici iş göremezlik günü), 3.1.32 (yıl içinde sürekli iş göremezlik bağlanan).
- Sektör tabloları ülke geneli, **NACE 4 hane** kırılımında: 3.1.1 (kaza), 3.1.2 (ölüm), 3.1.3 (geçici iş göremezlik), 3.1.30 (frekans/ağırlık hızı).
- **İl × NACE (2 hane) sigortalı ve işyeri sayısı VAR:** Tablo 1.11 → il inşaat payı hesaplanabilir. Tablo 1.10: il sigortalı serisi 2016–2023.
- Hücrelerin bir kısmı Excel formülü (`=SUM`) → okurken openpyxl `data_only` yetmeyebilir; toplamlar yeniden hesaplanmalı.
- **Sonuç:** Ana sonuç değişkeni "il inşaat kaza oranı" yerine **il toplam kaza/ölüm oranı** olur. İnşaat etkisi, il inşaat payıyla etkileşim + ülke geneli inşaat serisi ile dolaylı ölçülür. İl × NACE kaza tablosu için SGK'ya bilgi edinme başvurusu önerilir.
- **Güncelleme (2026-12-18, 14:20):** 2016, 2017, 2018, 2019, 2020, 2023, 2024, **2025** indirildi → `data\raw\<yıl>\`. Her yılda il × cinsiyet kaza, ölüm, geçici iş göremezlik ve sürekli iş göremezlik tabloları var; tablo başlıklarındaki yıllar doğru. 2025 sayesinde son dönem 3 yıl (2023–2025).
- ~~Eksik: 2021 ve 2022~~ → **14:20'de indirildi; SGK verisi 2016–2025 tam (10 yıl).** Her yılda Tablo 1.11 (il × faaliyet grubu sigortalı ve işyeri sayısı) var. 2025 yıllığındaki Tablo 1.10, 2016–2025 il sigortalı serisini tek tabloda veriyor.
- **Dış veriler (2026-12-18, 14:30):**
  - ✅ Nüfus 2014–2025 ve GSYH 2014–2024, 81 il (Eurostat NUTS3 = il) → `data/interim/eurostat_il_nufus_gsyh.csv`
  - ✅ Hasar + yeniden yapım (11 il): bina stoku, acil/ağır/yıkık/orta/az hasarlı konut (Mart 2023), orta ve üstü hasarlı konut/ticarethane (Ocak 2026), **kurası çekilen deprem konutu** (doz değişkeni) → `data/interim/deprem_il_hasar.csv` (kaynak notu yanında). PDF'ler `data/raw/external/sbb/`.
  - ✅ İl sınırları GeoJSON (OSM, ODbL) → `data/raw/external/geo/`
  - ✅ TÜİK yapı izni: "İllere göre yapı belgesi verilen daire sayısı 2010-2026" (kullanıcı indirdi) → yapı ruhsatı ve yapı kullanma izni daire sayısı, 81 il, 2014–2025 yıllık → `data/interim/tuik_il_yapi_izni_daire.csv` (il toplamları Türkiye toplamıyla tutuyor). **Dikkat:** 2023'te Hatay ruhsatı 3.970'e düşüyor, sonra 2025'te 69.066'ya çıkıyor; kapsam 2025 2. çeyrekten itibaren tüm yetkili idareleri içerecek şekilde genişlemiş olabilir (haber kaynağı, doğrulanmadı) → kamu deprem konutları (TOKİ/AFAD) 2023–2024 ruhsat verisinde eksik olabilir. Yeniden yapım dozu için `kura_konut_2026` daha güvenilir.
  - ✅ TÜİK iç göç 2022–2025 (81 il; nüfus, aldığı/verdiği/net göç, net göç hızı ‰) → `data/interim/tuik_il_ic_goc.csv`; ham dosyalar `raw/external/tuik/ic_goc_<yıl>.xls`. 2016–2021 yok (opsiyonel). **Bulgu:** 2023 net göç hızı Malatya −87,8‰, Hatay −79,1‰, Kahramanmaraş −44,3‰, Adıyaman −40,6‰; 2024'te pozitife dönüyor → payda kayması ciddi, §7'deki alternatif payda kontrolleri zorunlu.
  - ❌ İl GSYH'nin sektör kırılımı Eurostat'ta Türkiye için yok → inşaat payı SGK Tablo 1.11'den (sigortalı) hesaplanacak.
- Tablo numaraları yıla göre değişiyor: 2016 tek "Bölüm 3" dosyası (Tablo 3.2 kaza, 3.19 ölüm, 3.6 geçici iş göremezlik, 3.11 sürekli iş göremezlik); 2017'de 3.1.5/3.1.6/3.1.7/3.1.33; 2018 ve sonrası 3.1.4/3.1.5/3.1.6/3.1.32. Ayrıştırıcı tabloyu numarayla değil başlıktaki anahtar kelimeyle bulmalı.

### Faz 1 durumu (2026-12-18, 15:00) — ✅ ilk sürüm
- Proje: `proje kökü` (git, `.venv`, README, DURUM.md). Ara CSV'ler kaldırıldı; hat her şeyi ham dosyalardan yeniden üretir.
- Çıktı: `data/processed/panel_il_yil.csv` (81 il × 2016–2025 = 810 satır, 55 değişken), `docs/veri_sozlugu.md`, `reports/veri_kalite_raporu.md`.
- Kontroller: 326/326 ayrıştırma + 15/15 zorunlu panel kontrolü; 49 pytest (ham hücrelerden altın değerler). Yakalanan gerçek hatalar: 2025 NACE 38 "Atık toplama" satırının "Toplam" sanılması; Eurostat nüfusunun 1 Ocak olması (t+1 kaydırma).
- Bağımsız denetim tur 1 (3 istatistik uzmanı ajan + hakem) → `deprem-isg/reviews/`.

### Faz 0 — Fizibilite (ilk iş, ~1 oturum)
- [ ] SGK İstatistik Yıllıkları 2016–2024 (ve varsa 2025): **il × sektör kaza tablosu var mı?** Tablo adlarını ve kırılımı not et.
- [ ] İl × NACE sigortalı sayısı tablosu var mı?
- [ ] TÜİK yapı izni il bazlı yıllık seriyi kontrol et.
- [ ] AFAD/ÇŞB il bazlı hasar sayısını bul.
- [ ] **Karar noktası:** il×sektör veri var → tam plan; yok → yedek plan (il toplamı) + bilgi edinme başvurusu.

### Faz 1 — Veri hazırlama
- [ ] Yıllıkları indir → `data/raw/` (yıl başına klasör, dokunulmaz)
- [ ] Tabloları ayrıştır → uzun format tek CSV: `yil, il_kodu, il, nace, sigortali, kaza, olum, surekli_ig, gecici_ig_gun`
- [ ] İl adlarını plaka koduyla standartlaştır; NACE kodlarını yıllar arası eşleştir
- [ ] Dış verileri aynı anahtarla (`yil, il_kodu`) birleştir → `data/processed/panel.csv`
- [ ] Veri kalite raporu: eksik hücreler, aykırı yıllar, toplamların yıllık genel toplamla tutarlılığı

### Faz 2 — Keşifsel analiz
- [ ] Tedavi vs. donör ortalama trend grafikleri (2016–2024)
- [ ] Bölge illerinde sigortalı sayısı değişimi (payda kayması ne kadar?)
- [ ] Ön dönem paralel eğilim görsel kontrolü

### Faz 3 — Ana model
- [ ] SCM (havuzlanmış bölge + il bazlı)
- [ ] Placebo-in-space / in-time, permütasyon p-değerleri
- [ ] SDID ve event-study ile karşılaştırma

### Faz 4 — ML karşı-olgusal + sağlamlık
- [ ] LightGBM / GP tahmin tabanlı karşı-olgusal
- [ ] §7 kontrol listesinin tamamı
- [ ] Doz-yanıt (AS3), yan sektörler (AS5)

### Faz 5 — Raporlama
- [ ] Ana grafik: gerçek vs. sentetik inşaat kaza oranı (bölge)
- [ ] İl bazlı etki haritası (choropleth) + belirsizlik
- [ ] Yöntemler arası tutarlılık tablosu (SCM / SDID / ES-DiD / ML)
- [ ] "Ek kaza / ek ölüm" sayısal tahmini + aralık
- [ ] Politika önerileri (yeniden yapım ihalelerinde İSG şartları, denetim yoğunlaştırma)
- [ ] Kısıtlar bölümü (eksik bildirim, payda, kısa son dönem)
- [ ] PDF teslimi öncesi her sayfayı render edip düzeni kontrol et

## 10. Önerilen klasör yapısı

```
deprem-isg/
├── data/
│   ├── raw/            # SGK yıllıkları, TÜİK, AFAD (orijinal, değiştirilmez)
│   ├── interim/        # ayrıştırılmış tablolar
│   └── processed/      # panel.csv
├── notebooks/          # 01_eda, 02_scm, 03_sdid, 04_ml_cf, 05_robustness
├── src/                # parse_sgk.py, build_panel.py, models/, plots/
├── reports/figures/
├── DURUM.md            # oturumlar arası ilerleme notu
└── README.md
```

## 11. Araçlar

- Python: `pandas`, `pysyncon` veya `SparseSC` (SCM), `synthdid` portu / R `synthdid` (SDID), `pyfixest` (Poisson event-study), `lightgbm`, `geopandas` (harita).
- Alternatif: R tarafında `Synth`, `augsynth`, `synthdid`, `fixest` — SCM ekosistemi R'da daha olgun; karma kullanım olabilir.
- Paket seçimi Faz 3 başında kurulum testiyle kesinleşecek.

## 12. Açık sorular (kullanıcıya)

1. Proje kullanım amacı: ders/bitirme mi, yarışma mı, makale mi? → rapor formatı ve ML bileşeninin ağırlığı buna göre.
2. Teslim tarihi?
3. Ekip var mı, tek kişi mi?
4. R kullanımı kabul mü, yalnız Python mu?
5. SGK'ya bilgi edinme başvurusu yapılabilir mi (sonucu ~15 iş günü)?

## 13. Bir sonraki oturumda ilk 3 adım

1. Bu dosyayı oku, §12 açık sorularını yanıtla.
2. Faz 0: SGK yıllıklarında il×sektör kaza tablosunun varlığını kontrol et (en kritik belirsizlik).
3. Karar noktasına göre proje klasörünü kur ve `DURUM.md` başlat.
