# Veri sözlüğü — `data/processed/panel_il_yil.csv`

Bu dosya `scripts/build_panel.py` tarafından otomatik üretilir; elle düzenlemeyin.

Birim: il × yıl. Satır: 810 (81 il × 10 yıl, 2016–2025). Birincil anahtar: (plaka, yil).

## Kimlik

| Değişken | Tanım | Birim | Kaynak | Dolu yıllar | Eksik |
|---|---|---|---|---|---|
| `plaka` | İl plaka kodu | kod | SGK / config/iller.csv | 2016–2025 | 0 |
| `il` | İl adı | metin | SGK | 2016–2025 | 0 |
| `nuts3` | NUTS3 bölge kodu (TR'de il = NUTS3) | kod | Eurostat | 2016–2025 | 0 |
| `yil` | Takvim yılı (referans dönemi) | yıl | — | 2016–2025 | 0 |

## Tedavi göstergeleri

| Değişken | Tanım | Birim | Kaynak | Dolu yıllar | Eksik |
|---|---|---|---|---|---|
| `deprem11` | Tedavi grubu: 6 Şubat 2023 depremlerinden etkilenen 11 il (Adana, Adıyaman, Diyarbakır, Elazığ, Gaziantep, Hatay, Kahramanmaraş, Kilis, Malatya, Osmaniye, Şanlıurfa) | 0/1 | config/iller.csv (kullanıcı kararı 2026-12-18) | 2016–2025 | 0 |
| `ohal10` | Resmî OHAL ili (CK 6785, RG 08.02.2023/32098; 10 il, Elazığ yok) — sağlamlık | 0/1 | Resmî Gazete 32098 | 2016–2025 | 0 |
| `komsu1` | Tedavi grubuna sınır komşusu, tedavi dışı il (10 il; donör havuzundan çıkarılması önerilir) | 0/1 | OSM il sınırları (scripts/make_iller.py) | 2016–2025 | 0 |
| `sonrasi` | Deprem sonrası dönem (yil ≥ 2023) | 0/1 | türetilmiş | 2016–2025 | 0 |
| `tedavi` | deprem11 × sonrasi | 0/1 | türetilmiş | 2016–2025 | 0 |
| `kismi_tedavi` | 2023 yılı ve deprem11 ili (deprem 6 Şubat; yılın ~%90'ı tedavi sonrası) | 0/1 | türetilmiş | 2016–2025 | 0 |
| `siddet_kirilim` | 2018: SGK il tablosunda iş göremezlik süresi kırılımı tutarsız ('çalışır' payı %81, 5+ gün payı %13; diğer yıllar %51–61 / %22–35). kaza_g*, gig_gun* bu yılda karşılaştırılamaz | 0/1 | denetim tur 1 (R-03) | 2016–2025 | 0 |
| `nace_rev_b1` | Tablo 1.11 sınıflaması: 2 = NACE Rev.2, 2.1 = Rev.2.1 (2025; 41.10 'yapı projelerinin geliştirilmesi' 68.12'ye taşındı, ulusal inşaatın ≈%0,9'u) | sürüm | SGK Yıllık Tablo 1.11; denetim tur 1 (K07/H-04) | 2016–2025 | 0 |

## SGK sayımları (sonuç değişkenleri)

| Değişken | Tanım | Birim | Kaynak | Dolu yıllar | Eksik |
|---|---|---|---|---|---|
| `kaza` | İş kazası geçiren 4/1-a sigortalı sayısı | kişi | SGK Yıllık, il×cinsiyet iş kazası tablosu | 2016–2025 | 0 |
| `kaza_e` | İş kazası — erkek | kişi | aynı | 2016–2025 | 0 |
| `kaza_k` | İş kazası — kadın | kişi | aynı | 2016–2025 | 0 |
| `kaza_calisir` | Kaza günü işe devam eden (iş göremezlik yok) | kişi | aynı | 2016–2025 | 0 |
| `kaza_gun0` | Yalnız kaza günü iş göremez | kişi | aynı | 2016–2025 | 0 |
| `kaza_g2` | 2 gün iş göremez | kişi | aynı | 2016–2025 | 0 |
| `kaza_g3` | 3 gün iş göremez | kişi | aynı | 2016–2025 | 0 |
| `kaza_g4` | 4 gün iş göremez | kişi | aynı | 2016–2025 | 0 |
| `kaza_g5p` | 5+ gün iş göremez (ESAW 'üç günden uzun' tanımı kaza_g4 + kaza_g5p'ye karşılık gelir; 5+ ondan %4–9 dar) | kişi | aynı | 2016–2025 | 0 |
| `olum` | Yıl içinde iş kazası sonucu ölen | kişi | SGK Yıllık, il ölüm tablosu | 2016–2025 | 0 |
| `olum_e` | İş kazası ölümü — erkek | kişi | aynı | 2016–2025 | 0 |
| `olum_k` | İş kazası ölümü — kadın | kişi | aynı | 2016–2025 | 0 |
| `gig_gun` | İş kazası kaynaklı toplam geçici iş göremezlik süresi (ayakta+yatarak) | gün | SGK Yıllık, il geçici iş göremezlik tablosu | 2016–2025 | 0 |
| `gig_gun_yatarak` | Geçici iş göremezlik — hastanede yatarak | gün | aynı | 2016–2025 | 0 |
| `sig_ik` | Yıl içinde iş kazası nedeniyle sürekli iş göremezlik geliri bağlanan (kaza yılı fark etmeksizin) | kişi | SGK Yıllık, il sürekli iş göremezlik tablosu | 2016–2025 | 0 |
| `sig_ik_ayniyil` | …bunlardan kazası aynı yıl olanlar | kişi | aynı | 2016–2025 | 0 |
| `mh` | Meslek hastalığına tutulan (yalnız ile atanabilenler) | kişi | SGK Yıllık | 2016–2025 | 0 |
| `olum_mh` | Meslek hastalığı sonucu ölen | kişi | SGK Yıllık | 2016–2025 | 0 |
| `sig_mh` | Yıl içinde meslek hastalığı nedeniyle sürekli iş göremezlik geliri bağlanan | kişi | SGK Yıllık | 2016–2025 | 0 |

## SGK maruziyet (paydalar)

| Değişken | Tanım | Birim | Kaynak | Dolu yıllar | Eksik |
|---|---|---|---|---|---|
| `sigortali` | 4/1-a zorunlu sigortalı sayısı (revize seri; ana payda; referans ayı metaveride yok, yıl sonu varsayılır) | kişi | SGK 2025 Yıllığı, Tablo 1.10 (2016–2025) | 2016–2025 | 0 |
| `sigortali_t111` | Aynı, o yılın yıllığı Tablo 1.11 toplamı (2016: stajyer/kursiyer dahil, +359.345; 2018: Bingöl/Bitlis ±2) | kişi | SGK Yıllık, Tablo 1.11 | 2016–2025 | 0 |
| `isyeri` | 4/1-a işyeri sayısı | adet | SGK Yıllık, Tablo 1.11 | 2016–2025 | 0 |
| `insaat_sigortali` | İnşaat (NACE 41+42+43) zorunlu sigortalı sayısı (2016: stajyer dahil, revize yok; 2025: Rev.2.1) | kişi | SGK Yıllık, Tablo 1.11 | 2016–2025 | 0 |
| `insaat_isyeri` | İnşaat (NACE 41+42+43) işyeri sayısı | adet | SGK Yıllık, Tablo 1.11 | 2016–2025 | 0 |

## Türetilmiş oranlar

| Değişken | Tanım | Birim | Kaynak | Dolu yıllar | Eksik |
|---|---|---|---|---|---|
| `kaza_100k` | İş kazası hızı: kaza / sigortali × 100.000 | 100 bin sigortalı başına | türetilmiş | 2016–2025 | 0 |
| `kaza_g5p_100k` | Ciddi (5+ gün) iş kazası hızı — BİRİNCİL SONUÇ (2018'de NA: siddet_kirilim) | 100 bin sigortalı başına | türetilmiş | 2016–2025 | 81 |
| `olum_100k` | Ölümlü iş kazası hızı: olum / sigortali × 100.000 | 100 bin sigortalı başına | türetilmiş | 2016–2025 | 0 |
| `sig_ik_100k` | Sürekli iş göremezlik geliri bağlanma hızı | 100 bin sigortalı başına | türetilmiş | 2016–2025 | 0 |
| `gig_gun_kaza` | Kaza başına ortalama geçici iş göremezlik günü (2018'de NA) | gün/kaza | türetilmiş | 2016–2025 | 81 |
| `olum_kaza_1000` | Ölüm / kaza × 1000 (ağırlık ve eksik bildirim göstergesi) | ‰ | türetilmiş | 2016–2025 | 0 |
| `insaat_payi` | İnşaat sigortalısının toplam sigortalı içindeki payı | oran (0–1) | türetilmiş | 2016–2025 | 0 |
| `kaza_100k_nufus` | İş kazası / nüfus × 100.000 (alternatif payda) | 100 bin kişi başına | türetilmiş | 2016–2025 | 0 |
| `olum_100k_nufus` | İş kazası ölümü / nüfus × 100.000 (alternatif payda) | 100 bin kişi başına | türetilmiş | 2016–2025 | 0 |
| `sigortali_nufus` | Sigortalı / nüfus (kayıtlı istihdam yoğunluğu) | oran (0–1) | türetilmiş | 2016–2025 | 0 |

## Dış veriler

| Değişken | Tanım | Birim | Kaynak | Dolu yıllar | Eksik |
|---|---|---|---|---|---|
| `nufus` | Yıl sonu (31 Aralık) nüfus | kişi | Eurostat demo_r_pjanaggr3 (1 Ocak t+1); 2025: TÜİK ADNKS | 2016–2025 | 0 |
| `gsyh_milyon_tl` | GSYH, cari fiyatlarla | milyon TL | Eurostat nama_10r_3gdp (MIO_NAC) | 2016–2024 | 81 |
| `gsyh_kisi_pps` | Kişi başı GSYH, satın alma gücü standardı | PPS (EU27_2020) | Eurostat nama_10r_3gdp (PPS_EU27_2020_HAB) | 2016–2024 | 81 |
| `ruhsat_daire` | Yapı ruhsatı verilen daire sayısı | daire | TÜİK Yapı İzin İstatistikleri | 2016–2025 | 0 |
| `iskan_daire` | Yapı kullanma izin belgesi verilen daire sayısı | daire | TÜİK Yapı İzin İstatistikleri | 2016–2025 | 0 |
| `ruhsat_daire_1000` | Ruhsatlı daire / nüfus × 1000 | 1000 kişi başına | türetilmiş | 2016–2025 | 0 |
| `aldigi_goc` | İlin aldığı iç göç (2022–2025) | kişi | TÜİK İç Göç İstatistikleri | 2022–2025 | 486 |
| `verdigi_goc` | İlin verdiği iç göç (2022–2025) | kişi | TÜİK İç Göç İstatistikleri | 2022–2025 | 486 |
| `net_goc_hizi` | Net göç hızı (2022–2025) | ‰ | TÜİK İç Göç İstatistikleri | 2022–2025 | 486 |

## Deprem yoğunluğu (yalnız OHAL illeri; diğerleri 0)

| Değişken | Tanım | Birim | Kaynak | Dolu yıllar | Eksik |
|---|---|---|---|---|---|
| `hasar_konut_agir` | Acil yıkılacak + ağır hasarlı + yıkık konut (6 Mart 2023) | konut | SBB 2023 raporu, Tablo 20 (ÇŞİDB) | 2016–2025 | 0 |
| `hasar_konut_orta_ustu_2026` | Orta ve üstü hasarlı konut (26 Ocak 2026) | konut | SBB 2026 raporu, Tablo 7 (ÇŞİDB) | 2016–2025 | 0 |
| `kura_konut` | Kurası çekilen afet konutu (26 Ocak 2026, kümülatif) | konut | SBB 2026 raporu, Tablo 10 (AFAD, ÇŞİDB) | 2016–2025 | 0 |
| `hasar_agir_1000` | Ağır hasarlı konut / 2022 yıl sonu nüfusu × 1000 | 1000 kişi başına | türetilmiş | 2016–2025 | 0 |
| `kura_konut_1000` | Kurası çekilen afet konutu / 2022 yıl sonu nüfusu × 1000 (yeniden yapım dozu) | 1000 kişi başına | türetilmiş | 2016–2025 | 0 |
