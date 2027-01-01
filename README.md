# Enkazdan Sonra: 6 Şubat 2023 Depremleri Sonrası Yeniden Yapımın Ciddi İş Kazalarına Etkisi

*Sentetik Fark-içinde-Farklar ve Poisson Olay Çalışması*

**Araştırma sorusu.** 6 Şubat 2023 depremlerinden etkilenen 11 ilde (deprem bölgesi) 2024–2025 yıllarında ciddi iş
kazası hızı (5+ gün iş göremezlik), "deprem olmasaydı" karşı-olgusal düzeyine göre ne kadar değişti? Değişimin ne
kadarı sektör bileşiminden (inşaatın payının artması), ne kadarı sektör içi riskten geliyor?

**Yöntem.** Poisson sabit etkiler olay çalışması, sentetik fark-içinde-farklar (SDID) ve randomizasyon çıkarımı;
ön dönem eğilimine karşı önceden belirlenmiş yorum kuralı; karşılaştırma illerinden öğrenen makine öğrenmesi
karşı-olgusalı. Dondurulmuş analiz planı: [`docs/on_analiz_plani_v1.md`](docs/on_analiz_plani_v1.md) (etiket `plan-v1`)
ve ML eki [`docs/on_analiz_plani_v1_ek_ml.md`](docs/on_analiz_plani_v1_ek_ml.md) (etiket `plan-v1-ek-ml`); plandan
sapmalar [`docs/sapmalar.md`](docs/sapmalar.md). Özet sonuçlar: [`reports/bulgular_ozeti.md`](reports/bulgular_ozeti.md).
Genel çalışma planı: [`docs/proje_plani.md`](docs/proje_plani.md).

**ML tahmin modülü (keşifsel, plan dışı).** İl bazında ciddi iş kazası sayısının 2026/2027 tahmini
(`scripts/tahmin_2027.py`, [`reports/tahmin_2027.md`](reports/tahmin_2027.md)) ve aynı modelle deprem bölgesi için
"deprem olmasaydı" sayıları (`scripts/deprem_olmasaydi.py`, [`reports/deprem_olmasaydi.md`](reports/deprem_olmasaydi.md));
ortak kod `src/deprem_isg/sayi_tahmin.py`. Keşifsel duyarlılık ve güç hesapları: `scripts/kesif_payda_esaw.py`,
`scripts/kesif_guc_kalicilik.py`.

**Adlandırma.** Metinlerde "deprem bölgesi" = depremden etkilenen 11 il (kodda `deprem11`; dondurulmuş plan ve
denetim raporlarında "Deprem-11").

**Denetim.** Her aşama ayrı YZ oturumlarında çalışan denetçiler (resmî istatistik, nedensel çıkarım, kod) ve bir hakem
tarafından denetlenir; raporlar [`reviews/`](reviews/) klasöründe.

## Hızlı başlangıç

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python scripts/make_manifest.py --check   # ham veri bütünlüğü
.venv/Scripts/python scripts/build_panel.py             # panel + sözlük + kalite raporu
.venv/Scripts/python -m pytest                          # testler (altın değerler dahil)
```

## Ham veriyi edinme

Ham dosyalar boyut ve üçüncü taraf lisansı nedeniyle depoda yoktur; `data/raw/MANIFEST.sha256` kullanılan
sürümlerin özetlerini içerir (`scripts/make_manifest.py --check` ile doğrulanır).

| Klasör | Nereden |
|---|---|
| `data/raw/<yıl>/` (2016–2025) | SGK → İstatistik → Yıllık İstatistikler; her yılın zip'i (Bölüm 1 ve 3-1 kullanılır) |
| `data/raw/external/eurostat/` | Eurostat API: `demo_r_pjanaggr3`, `nama_10r_3gdp` (MIO_NAC, PPS_EU27_2020_HAB), `geoLevel=nuts3` |
| `data/raw/external/tuik/` | TÜİK Veri Portalı: "İllere göre yapı belgesi verilen daire sayısı", "İllerin aldığı göç, verdiği göç…" (2022–2025) |
| `data/raw/external/sbb/` | SBB: 2023 Kahramanmaraş ve Hatay Depremleri Raporu; Yeniden İmar ve Gelişme Raporu (2026). `deprem_il_hasar.csv` depodadır. |

Dosya adları ve tablo ayrıntıları için her klasördeki `KAYNAK.md`.

## Klasör yapısı

```
config/iller.csv              81 il: plaka, ad, NUTS3, OHAL (scripts/make_iller.py üretir)
data/raw/<yıl>/               SGK İstatistik Yıllıkları 2016–2025 (depoya girmez)
data/raw/external/            Eurostat, TÜİK, SBB, GeoJSON (+ KAYNAK.md dosyaları)
data/raw/MANIFEST.sha256      ham dosyaların SHA-256 özetleri
data/processed/               panel_il_yil.csv (810 × 60), kontrol_kaydi.csv
docs/veri_sozlugu.md          otomatik veri sözlüğü
reports/veri_kalite_raporu.md otomatik kalite raporu
src/deprem_isg/               iller, sgk (ayrıştırıcılar), external, panel, checks
tests/                        altın değer, panel ve normalizasyon testleri
reviews/                      bağımsız uzman denetim raporları
```

## Veri kaynakları

| Kaynak | İçerik | Kapsam |
|---|---|---|
| SGK İstatistik Yıllığı (Bölüm 1, 3-1) | iş kazası, ölüm, geçici/sürekli iş göremezlik, meslek hastalığı; 4/1-a sigortalı ve işyeri (toplam, inşaat) | 81 il × 2016–2025 |
| Eurostat demo_r_pjanaggr3, nama_10r_3gdp | nüfus (1 Ocak), GSYH (cari TL, kişi başı PPS) | 81 il × 2014–2025 / 2014–2024 |
| TÜİK Yapı İzin İstatistikleri | yapı ruhsatı ve yapı kullanma izni (daire) | 81 il × 2010–2025 |
| TÜİK İç Göç İstatistikleri | aldığı/verdiği/net göç, ADNKS nüfus | 81 il × 2022–2025 |
| SBB deprem raporları (2023, 2026) | hasarlı konut, bina stoku, kurası çekilen afet konutu | 11 OHAL ili |
| İl sınırları GeoJSON (Turhan, tr-geojson; OpenStreetMap, ODbL) | iller arası komşuluk (`komsu1`) | 81 il |

## Temel tasarım kararları

1. **Payda:** SGK 4/1-a zorunlu sigortalı (kaza verisiyle aynı kapsam). Alternatif payda (nüfus) sağlamlık için panelde.
2. **Nüfus hizalaması:** Eurostat 1 Ocak (t+1) = TÜİK yıl sonu (t); örtüşen il-yıllarda birebir doğrulandı.
3. **Sayfa bulma:** SGK tablo numaraları yıla göre değiştiği için sayfalar başlık metniyle bulunur; sütun etiketleri her okumada doğrulanır.
4. **Toplam bütünlüğü:** Σ il + ile atanmamış satırlar = SGK "Toplam" satırı (her tablo, her yıl).
5. **Tedavi:** deprem bölgesi (`deprem11`); resmî OHAL-10 (CK 6785, Elazığ yok) sağlamlık. Sonrası 2023–2025; 2023 akut faz ayrı.
6. **Payda serisi:** güncel yıllığın revize Tablo 1.10'u (2016 yıllık değeri stajyer/kursiyer içeriyordu).
7. **Kırılmalar işaretli:** 2018 iş göremezlik süresi kırılımı (`siddet_kirilim`), 2025 NACE Rev.2.1 (`nace_rev_b1`).

## Bilinen sınırlılıklar (ayrıntı: reports/veri_kalite_raporu.md)

- SGK il tablolarında il × sektör kaza kırılımı yok → inşaat etkisi dolaylı (il inşaat payı, doz değişkeni).
- 2023'te OHAL illerinde iş kazası ölümleri sıçrıyor; deprem anında iş başında ölenlerin iş kazası sayılıp sayılmadığı doğrulanmalı.
- Ulusal kaza sayısı 2016→2025 2,7 kat arttı (bildirim iyileşmesi olası) → yalnız kontrol gruplu tasarımlar anlamlı.
- 2023 göç şoku (Hatay −79‰, Malatya −88‰) oran paydasını kaydırır.
- Meslek hastalığının %10–30'u ile atanamıyor → `mh` il düzeyinde zayıf.
- 2025 tablolarında NACE Rev.2.1'e geçiş (inşaat 41–43 kodları korunuyor).

## Lisans

- **Kod** (`src/`, `scripts/`, `tests/`): [MIT](LICENSE).
- **Kod dışı içerik** (işlenmiş veri `data/processed/`, `docs/`, `reports/`, `reviews/`, bu README):
  [CC BY 4.0](LICENSE-data). Kullanırken atıf: Çankaya, S. ve Biçer, B. Ö. (2026), bu depo.
- **Üçüncü taraf verileri:** işlenmiş veriler SGK, TÜİK, Eurostat ve SBB istatistiklerinden türetilmiştir; bu
  kurumların kullanım koşulları geçerlidir. `komsu1` değişkeni OpenStreetMap verisinden üretilmiş il sınırlarından
  türetilmiştir: © OpenStreetMap katkıcıları, [ODbL](https://opendatacommons.org/licenses/odbl/).
