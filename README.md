# Enkazdan Sonra — 6 Şubat 2023 depremleri sonrası yeniden yapımın iş güvenliğine etkisi

**Araştırma sorusu.** 2023 Kahramanmaraş merkezli depremlerden sonra OHAL ilan edilen 11 ilde iş kazası ve
ölümlü iş kazası hızları, "deprem olmasaydı" karşı-olgusal senaryosuna göre ne kadar değişti? Etki,
yeniden yapım yoğunluğuyla (kurası çekilen afet konutu) birlikte artıyor mu?

**Yöntem (plan).** Sentetik kontrol (SCM), sentetik fark-içinde-fark (SDID), olay çalışması (event-study)
Poisson FE ve makine öğrenmesi tabanlı karşı-olgusal tahmin; placebo ve sağlamlık analizleriyle.
Ayrıntılı plan: [`docs/proje_plani.md`](docs/proje_plani.md).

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
data/processed/               panel_il_yil.csv (810 × 55), kontrol_kaydi.csv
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

## Temel tasarım kararları

1. **Payda:** SGK 4/1-a zorunlu sigortalı (kaza verisiyle aynı kapsam). Alternatif payda (nüfus) sağlamlık için panelde.
2. **Nüfus hizalaması:** Eurostat 1 Ocak (t+1) = TÜİK yıl sonu (t); örtüşen il-yıllarda birebir doğrulandı.
3. **Sayfa bulma:** SGK tablo numaraları yıla göre değiştiği için sayfalar başlık metniyle bulunur; sütun etiketleri her okumada doğrulanır.
4. **Toplam bütünlüğü:** Σ il + ile atanmamış satırlar = SGK "Toplam" satırı (her tablo, her yıl).
5. **Tedavi:** OHAL 11 il; sonrası 2023–2025; 2023 kısmi tedavi yılı olarak işaretli.

## Bilinen sınırlılıklar (ayrıntı: reports/veri_kalite_raporu.md)

- SGK il tablolarında il × sektör kaza kırılımı yok → inşaat etkisi dolaylı (il inşaat payı, doz değişkeni).
- 2023'te OHAL illerinde iş kazası ölümleri sıçrıyor; deprem anında iş başında ölenlerin iş kazası sayılıp sayılmadığı doğrulanmalı.
- Ulusal kaza sayısı 2016→2025 2,7 kat arttı (bildirim iyileşmesi olası) → yalnız kontrol gruplu tasarımlar anlamlı.
- 2023 göç şoku (Hatay −79‰, Malatya −88‰) oran paydasını kaydırır.
- Meslek hastalığının %10–30'u ile atanamıyor → `mh` il düzeyinde zayıf.
- 2025 tablolarında NACE Rev.2.1'e geçiş (inşaat 41–43 kodları korunuyor).
