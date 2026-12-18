# Tur 1 — Kod ve veri hattı denetimi (sessiz yanlış sonuç, kırılganlık, tekrarlanabilirlik)

Denetlenen sürüm: `src/` içeriği `d1f66a9` = `301883b` (iki commit arasında `src/`, `scripts/`, `tests/` değişmedi; yalnız README, `.gitattributes`, `docs/proje_plani.md` eklendi).
Tarih: 2026-12-18. Orijinal kod ve veri değiştirilmedi. Bütün deneyler projenin geçici bir kopyasında ve bellek içinde yapıldı. Deney betikleri: `C:/Users/samic/AppData/Local/Temp/claude/s/787286598575/scratchpad/review_kod/` (`mutate.py`, `golden.py`, `numscan.py`, `yearchk.py`, `codechk.py`, `nace.py`, `ek9.py`).

**Genel hüküm.** Hat bugünkü ham dosyalarla doğru sayıları okuyor: bağımsız okuduğum 22 SGK hücresinin ve 7 dış veri hücresinin hepsi eşleşti, 3240 il satırında il kodu ile il adı tutarlı. Hat aynı makinede deterministik. Ancak koddaki "düzen değişirse sessizce yanlış veri üretmez" iddiası **kısmen yanlış**: 21 sütun mutasyonundan 6'sı hiçbir kontrole takılmadan yanlış çıktı üretti. Yayımlanan CSV de bellekteki paneli **yuvarlayarak** yazıyor. Testler yalnız bellekteki paneli sınadığı için bunu görmüyor.

---

## 1. Özet — en kritik 5 bulgu

| # | Önem | Bulgu | Kanıt |
|---|---|---|---|
| 1 | YÜKSEK | **Başlık doğrulaması eksik.** `kaza_g2/g3/g4/g5p` (özellikle Kadın bloğu), `gig_gun_yatarak` ve `sig_mh` sütunları yer değiştirse bile tüm kontroller GEÇTİ diyor. Bunlardan `kaza_g5p`, ESAW'a en yakın ana sonuç değişkeni. | Mutasyon testi: 21 senaryonun 6'sı **sessiz yanlış** (§5.1) |
| 2 | YÜKSEK | **CSV hassasiyet kaybı.** `float_format="%.6g"` nüfusu ve GSYH'yi 6 anlamlı basamağa yuvarlıyor. Etkilenen il-yıl: `nufus` 184 (en büyük hata 49 kişi), `gsyh_milyon_tl` 548 (en büyük hata 7,08 milyon TL). CSV'den hesaplanan 2022 Σ nüfus 85.279.592, gerçek değer ise 85.279.553. | `golden.py`: İstanbul 2016 ham değer 14.804.116, CSV'de `1.48041e+07` |
| 3 | YÜKSEK | **SGK dosyalarında yıl doğrulanmıyor.** 2020–2023 Bölüm 1 dosya adlarında yıl yok. Yanlış klasöre konmuş bir yılın dosyası sessizce o yıl diye ayrıştırılır. Tablo başlığında yıl yazıyor ama kontrol edilmiyor (iç göçte bu kontrol var). | `yearchk.py`: bugün 50/50 tablo doğru yılda. Risk gizil ama tetiklenince tamamen sessiz kalır. |
| 4 | YÜKSEK | **Raporlanan SHA-256 doğrulanamıyor.** Kalite raporundaki `de9ca820…` Windows'ta pandas'ın CRLF ile yazdığı dosyanın özeti. Git'te saklanan (LF) dosyanın özeti `2b30fbe1…`. Raporun git alanı `commit yok+değişiklik` diyor: çıktının hangi kodla üretildiği kayıtlı değil. | §6 |
| 5 | ORTA | **Sınıflama ve tanım kırılmaları kodda işaretlenmiyor.** 2025 Tablo 1.11 NACE Rev.2.1 kullanıyor: 45. bölüm kalkmış, 41'in adı "İkamet amaçlı olan ve olmayan binaların inşaatı" olmuş. `insaat_sigortali` ve `insaat_payi` serilerinde 2025 kırılması var. 2016'da Ek-9 satırı yok, 2017+ `sigortali`ya giriyor (~25–65 bin kişi). | `nace.py`, `ek9.py` |

Diğer önemli bulgular (ORTA): `fillna(0)` OHAL ilinde de eksik dozu "hasarsız" yapabiliyor. Aykırı değer kuralı düşük tabandan gelen sıçramaları kaçırıyor (Adıyaman 2023 ölüm 3→11 işaretlenmedi). Ayrıştırma kaydındaki 326 "kontrolün" 72'si hep GEÇTİ diyen bilgi satırı. `_num` metin hücrede "1,234"→1 ve "2.5"→25 üretiyor (gizil). Hat başlamadan manifesto doğrulanmıyor.

---

## 2. Bulgular tablosu

| ID | Önem | Dosya:satır | Sorun | Senaryo (girdi → yanlış çıktı) | Önerilen düzeltme |
|---|---|---|---|---|---|
| K01 | YÜKSEK | `sgk.py:193-202` (`parse_kaza`) | Yalnız 10 başlık hücresi doğrulanıyor. Alt başlık satırında E bloğunda yalnız sütun 2 ("çalışır") ve 7 ("5+"), K bloğunda hiçbiri kontrol edilmiyor. İç tutarlılık (Σ kırılım = E) sıraya duyarsız. Σ il = Toplam karşılaştırması da aynı sütun indeksiyle yapıldığından sütunun kimliğini değil yalnız satırların eksiksizliğini doğruluyor. | SGK 2/3/4 gün sütunlarını ya da K bloğunda 4↔5+ sırasını değiştirirse `kaza_g2…g5p` yanlış etiketlenir ve hiçbir kontrol düşmez. **Mutasyonla yeniden üretildi** (§5.1, satır 1, 2, 4, 8). | Kullanılan her sütunun etiketini doğrula. Kısa sayısal etiketlerde ("2", "3", "4") tam eşitlik kullan. Örnek kod §2.1'de. |
| K02 | YÜKSEK | `sgk.py:264-268` (`parse_gig`) | Sütun 2 ve 12'nin ikisi de yalnız "Geçici" diye doğrulanıyor. Ayakta ile yatarak birbirinden ayırt edilmiyor. | Ayakta (2–11) ↔ yatarak (12–21) blokları yer değiştirirse `gig_gun_yatarak` ayakta günlerini taşır. Toplam simetrik olduğu için kontroller geçer. **Yeniden üretildi.** | `_assert_label(rows,h,2,"Ayakta")`, `_assert_label(rows,h,12,"yatarak")`; h+1 satırında 2/7/12/17 = Erkek/Kadın/Erkek/Kadın. |
| K03 | YÜKSEK | `sgk.py:303-318` (`parse_sig`) | `sig_mh = v[17]` (sütun 19). h+1 sütun 17 ("Meslek") ile h+2 sütun 17–19 doğrulanmıyor. MH için E+K=T iç kontrolü yok. `_check_total` aynı sütunu kullandığından değişikliği görmez. | MH K ↔ MH T (18↔19) yer değiştirirse `sig_mh` kadın sayısını taşır ve kontroller geçer. **Yeniden üretildi.** | Etiket doğrulamasına (1,17) "Meslek", (2,17..19) "Erkek/Kadın/Toplam" ekle. `bad` koşuluna `v[15]+v[16]!=v[17]` ekle. |
| K04 | YÜKSEK | `build_panel.py:54` | `float_format="%.6g"` tüm float sütunları 6 anlamlı basamağa yuvarlıyor. `nufus`, `gsyh_milyon_tl`, `ruhsat_daire`, `aldigi_goc` ve `hasar_*` aslında tamsayı ama float olarak taşınıyor. Bilimsel gösterim de oluşuyor (`1.48041e+07`). | İstanbul 2016 nüfusu 14.804.116 → CSV'de 14.804.100. Etkilenen il-yıl: nufus 184, gsyh 548. CSV'den yeniden hesaplanan oranlar paneldekilerle birebir tutmaz. Testler (`conftest.panel`) bellekteki df'yi sınadığı için yakalamaz. | `float_format` kaldırılmalı (ya da `"%.15g"` kullanılmalı). Sayım niteliğindeki dış değişkenler `astype("Int64")` yapılmalı. CSV'yi geri okuyup karşılaştıran test eklenmeli (§7-T1). |
| K05 | YÜKSEK | `sgk.py:102-113`, `parse_*` | Tablo başlığındaki yıl `yil` ile karşılaştırılmıyor. `yearbook_file` dosyayı yalnız "BÖLÜM n" kalıbıyla seçiyor. 2020–2023 Bölüm 1 dosya adlarında yıl yok. | 2021 klasörüne yanlışlıkla 2020'nin "YILLIK BÖLÜM 1 Sigortalı ve İş Yeri İstatistikleri.xlsx" dosyası konursa (adları aynı) 2021 sigortalı sayıları 2020 değerleriyle **sessizce** dolar. Bütün iç kontroller geçer. | `find_sheet` sonrasında: `yrs=set(re.findall(r"\b(20\d\d)\b", ilk_4_satir_metni)); assert yrs=={str(yil)}`. Bugünkü dosyalarda 50/50 tablo bu kuralı geçiyor (`yearchk.py`). |
| K06 | YÜKSEK | `build_panel.py:54,60,65`, `checks.py:288` | SHA-256 platforma bağlı bayttan hesaplanıyor: pandas Windows'ta varsayılan olarak `os.linesep` = CRLF yazıyor. `.gitattributes` `*.csv eol=lf` LF saklıyor. `_git()` çıktıyı commit'ten önce damgaladı (`commit yok+değişiklik`). | Rapordaki SHA `de9ca820…`, git'ten çekilen dosyanın SHA'sı `2b30fbe1…`. Linux/Mac'te ya da temiz bir clone'da kimse rapordaki özeti yeniden üretemez. | `to_csv(..., lineterminator="\n")`. Özeti LF baytlarından hesapla. Raporu commit'ten sonra üret ya da `src/`+`scripts/` dosyalarının birleşik SHA'sını "kod özeti" olarak rapora yaz. |
| K07 | ORTA | `sgk.py:364`, `panel.py:72-73,81` | 2025 Tablo 1.11 NACE Rev.2.1 kullanıyor: 45. bölüm yok (87 NACE satırı), 41 yeniden adlandırılmış (Rev.2.1'de "bina projelerinin geliştirilmesi" F'den çıkmış olabilir; resmî eşleme tablosuyla **doğrulanmalı**). Kod bu kırılmayı yalnız log'daki "87 NACE satırı" ifadesiyle ele veriyor ve kırılmayı işaretlemiyor. | `insaat_sigortali` ve `insaat_payi` 2024→2025'te tanım değişikliği taşıyabilir. Ulusal pay %12,0 → %12,6. Tedavi sonrası dönemin son yılında ölçüm kırılması DiD/SCM tahminini yanlı yapar. | NACE satır etiketlerini yıllar arasında karşılaştıran bir kontrol ekle (41/42/43 etiketi değişirse UYARI). Panelde `nace_rev` (2/2.1) sütunu olsun. Veri sözlüğüne not düşülmeli. |
| K08 | ORTA | `sgk.py:385-394`, `panel.py:70` | 2016 tablosunda Ek-9 satırı yok (kodsuz: `[]`). 2017+ Ek-9 (40.840 → 25.192 kişi) `sigortali` toplamına giriyor. Sözlük "tüm faaliyetler + Ek-9" diyor. | 2016–2017 `sigortali` serisinde ~0,3%'lük tanım kırılması var. İl düzeyinde büyük şehirlerde (Ek-9 ev hizmetleri) daha büyük olabilir. | Sözlüğe 2016 notu düşülmeli. İstenirse tutarlı seri için `sigortali_nace` (Ek-9 hariç) ayrı sütun olarak eklenmeli. |
| K09 | ORTA | `panel.py:141` | `df[hcols].fillna(0.0)` yalnız OHAL dışını değil, OHAL ilinde `n22` eksik olduğu için oluşan NaN dozları da 0 yapıyor. | Bir OHAL ilinin 2022 nüfusu eksik olursa (ör. Eurostat dosyası güncellenip bir NUTS kodu değişirse) `hasar_agir_1000` = `kura_konut_1000` = 0 olur, yani o il "hasarsız" sayılır. Hiçbir ZORUNLU kontrol dozun OHAL'de pozitif olduğunu sınamıyor. | `m = df.ohal==0; df.loc[m,hcols]=df.loc[m,hcols].fillna(0)`, ardından `assert df.loc[df.ohal==1,hcols].notna().all().all() and (df.loc[df.ohal==1,"kura_konut"]>0).all()`. |
| K10 | ORTA | `external.py:135-141`, `panel.py:95-100` | SBB Tablo 10'da OHAL dışı 4 ilde kura konutu var (Sivas 164, Kayseri 288, Bingöl 89, Tunceli 298 = 839). Kod bunları atıp 0 yazıyor. Hasar değişkenleri 2016–2022 satırlarında da tekrarlanıyor (zamanla sabit), sözlükte bu yazmıyor. | Kontrol grubunda bu 4 il "dozu 0" sayılıyor (kontrol kirlenmesi). Bir kullanıcı `hasar_konut_agir` sütununu yıllar boyunca toplarsa 10 kat şişmiş değer alır. | 4 ilin değerleri CSV'ye eklenmeli ve doz sütunlarında bu değerler kullanılmalı. Tasarım açısından bu iller kontrol havuzundan çıkarılmalı mı, nedensel denetçiyle birlikte karar verilmeli. Sözlüğe "zamanla sabit (kesitsel)" notu düşülmeli. |
| K11 | ORTA | `checks.py:242-252` | Aykırı değer kuralı `prev >= base` asimetrik: düşük tabandan büyük artışlar hiç işaretlenmiyor. Yalnız 3 değişken (kaza, sigortalı, ölüm) taranıyor. Kural hep GEÇTİ yazıyor. | Mevcut kural 46 işaret veriyor. `max(prev,cur) >= base` kuralı kaza'da 6, ölümde 37 ek işaret buluyor. Örnek: **Adıyaman 2023 ölüm 3→11** (OHAL ili, tedavi yılı), Ardahan 2017 kaza 36→182. `insaat_sigortali` (6 sıçrama), `gig_gun`, `kaza_g5p` hiç taranmıyor. | `d=d[np.maximum(d.prev,d[col])>=base]`. Taramaya `kaza_g5p`, `insaat_sigortali`, `gig_gun`, `sig_ik`, `nufus`, `ruhsat_daire` eklenmeli. Ölüm gibi küçük sayımlarda oran yerine Poisson tabanlı bir eşik (ör. |z|>3) daha uygun. |
| K12 | ORTA | `sgk.py:225,252,291,319,395`; `sgk.py:63-64` | "boş hücre sayısı" kaydı sayı ne olursa olsun `True` yazıyor. `data_only=True` ile açılan dosyada önbelleksiz formül hücresi `"=..."` olarak değil `None` olarak gelir; bu yüzden `startswith("=")` dalı ölü koddur ve formül hücresi sessizce 0 olur. 326 kayıttan 72'si (boş hücre 50, hacim 12, dipnot 10) hep GEÇTİ diyen bilgi satırı. "326/326 geçti" özeti bu yüzden şişkin. | Ham dosya LibreOffice ya da openpyxl ile yeniden kaydedilirse önbellek kaybolur, il hücreleri None→0 olur. Toplam satırı da formülse Σ il = Toplam = 0 eşitliği dahi tutabilir. | İl satırlarında `nones>0` ise KALDI (ya da UYARI sınıfı). `ParseLog`a `sinif` alanı eklenip bilgi satırları kontrol sayımından ayrılmalı. Önbelleksiz formül, ayrı `data_only=False` taramasıyla tespit edilmeli. |
| K13 | ORTA | `sgk.py:50-68` (`_num`) | Metin hücrede "." binlik ayırıcı kabul edilip siliniyor, "," ondalığa çevriliyor, sonuç `int()` ile **kırpılıyor**. Float hücrelerde tamsayı olmama hata veriyor, metinde vermiyor (tutarsız). `bool` 1 sayılıyor. Unicode rakamlar (ör. "٣") kabul ediliyor. | `"1,234"`→**1**, `"2.5"`→**25**, `"12,7"`→**12**, `"1.234,5"`→1234, `True`→1 (hepsi hatasız). Bugünkü veride hiç metin hücre yok (58.490 hücrenin hepsi `int`, `numscan.py`). Risk gizil. | `if isinstance(x,bool): raise`; metin için yalnız `re.fullmatch(r"\d{1,3}(\.\d{3})+|\d+", s)` kabul edilsin, gerisi hata versin. |
| K14 | ORTA | `build_panel.py:42-46` | Hat ham dosyaları manifestoya karşı doğrulamadan çalışıyor. `make_manifest.py` argümansız çalıştırılırsa manifestoyu sessizce yeniden yazıyor. | Ham dosya değişir ya da revize TÜİK dosyası üzerine yazılırsa panel değişir ama kimse fark etmez. | `main()` başında `make_manifest --check` mantığını çağır, fark varsa çık. Yeniden yazma için `--write` bayrağı zorunlu olsun. |
| K15 | ORTA | `requirements.txt` | Yalnız doğrudan bağımlılıklar sabitlenmiş. `python-dateutil`, `pytz`, `tzdata`, `et_xmlfile` serbest. Python 3.12 yalnız yorumda yazıyor. `pyarrow` kurulu değil, bu yüzden betik belgesinde vaat edilen parquet sessizce üretilmiyor (`except ImportError: pass`). | Farklı bir ortamda `tzdata`/`dateutil` sürümü değişebilir (bu hatta etkisi düşük). Parquet çıktısı beklenen bir kullanıcı onu bulamaz. | `pip freeze > requirements.lock` (ya da hash'li pip-tools). `pyproject.toml` içinde `requires-python = "==3.12.*"`. Parquet ya bağımlılığa eklenmeli ya belgeden çıkarılmalı. |
| K16 | DÜŞÜK | `external.py:94` | `pivot_table` varsayılan olarak `aggfunc="mean"` kullanıyor: aynı (il, yıl) için iki satır varsa (ör. hem geçici hem revize yıl satırı) değerler sessizce **ortalanır**. | TÜİK dosyası bir yılı iki kez içerirse ruhsat sayısı iki değerin ortalaması olur. | `df.pivot(index=["plaka","yil"], columns="degisken", values="deger")` (yinelenen satırda hata verir). Ayrıca 4 çeyreğin toplamı = yıllık satır kontrolü eklenmeli. |
| K17 | DÜŞÜK | `external.py:105-107,119` | Satır 107 (`x.strip() not in ("",)`) işlevsiz: asıl ayıklamayı `require_plaka` try/except yapıyor. `verdigi_goc` Toplam'a karşı kontrol edilmiyor. `net_goc_hizi` yeniden hesaplanıp doğrulanmıyor. | Etkisi yok ama okuyanı yanıltıyor. Verdiği göç sütununda kayma olsa yalnız "aldığı − verdiği = net" kontrolüne kalır. | Satır 107 silinmeli. Toplam kontrolüne `("verdigi_goc",3)` eklenmeli. |
| K18 | DÜŞÜK | `panel.py:124-127` | Eurostat ile TÜİK örtüşme kontrolü örtüşme hiç yoksa `all()` boş kümede True döndüğü için geçiyor. | İç göç dosyaları 2022 öncesine kayarsa ya da Eurostat yeni sürümünde yıl kayarsa kontrol "0 il-yıl; maks fark=nan" yazıp GEÇTİ der. | `ok = len(both) >= 3*81 and (diff<0.5).all()`. |
| K19 | DÜŞÜK | `sgk.py:154-161` | İl satırı yalnız B sütunundaki adla eşleniyor. A sütunundaki il kodu çapraz doğrulanmıyor. | Kaynakta kod ile ad kayarsa (ör. bir satır eksik, adlar yukarı kaymış) fark edilmez. Bugün 3240 satırın hepsi tutarlı (`codechk.py`). | `if int(str(r[0]).strip()) != p: raise`. |
| K20 | DÜŞÜK | `sgk.py:177-181` | Başlık kalıpları kapsamı ("4-1/a") zorunlu tutmuyor. Bugün tek eşleşme zorunluluğu ve 3-1 dosya seçimi koruyor. | SGK 4/a başlığını değiştirip aynı dosyaya 4/b tablosu koyarsa yanlış kapsam seçilebilir. Kaza/ölüm tablolarında İşyeri etiketi gibi ek bir koruma yok. | Kalıplara `4-?1/ ?a` koşulu eklenmeli. |
| K21 | DÜŞÜK | `checks.py:216-231` | ZORUNLU kontrollerin bir kısmı yapı gereği hep geçer: "sütunlar = sözlük" (`build_panel` zaten `df[COLUMNS]` yapıyor), "OHAL = 11" (iller.csv testi), "kaza = kırılımlar toplamı" ve "kaza = E+K" (ayrıştırıcı zaten sınıyor). Bağımsız bir kaynakla çapraz kontrol yok. | "15/15 geçti" güven duygusu veriyor ama bağımsız bilgi taşıyan kontrol sayısı daha az. | SGK ulusal özet tablosuyla (ör. Tablo 3.1.1 ulusal iş kazası/ölüm toplamı, il tablosundan bağımsız) Σ81 il + atanmamış karşılaştırması eklenmeli. |
| K22 | DÜŞÜK | `data/raw/external/sbb/KAYNAK.md`, `external.py:135-139` | Elazığ `konut_orta_2023` = 1523 bölge toplamından türetilmiş. Bu yüzden o sütunun "Σ 11 il = rapor toplamı" kontrolü döngüsel, hep geçer. 839 sihirli sayı olarak kodda. | Kontrol bilgi taşımıyor. | Türetilmiş hücre CSV'de bayrakla işaretlenmeli. 839, 4 ilin satırları CSV'ye eklenerek koddan kaldırılmalı. |
| K23 | DÜŞÜK | `sgk.py:421-422` | `read_only` çalışma kitapları kapatılmıyor (20 dosya tanıtıcısı açık kalıyor). | Windows'ta test oturumu boyunca ham dosyalar kilitli kalıyor. Veri bozmaz. | `try/finally: wb.close()`. |
| K24 | DÜŞÜK | `build_panel.py:54` | UTF-8 BOM'suz yazılan CSV Türkçe Excel'de açılınca `il` sütunu bozuk görünür. Bilimsel gösterim Türkçe yerel ayarda yanlış ayrıştırılabilir. | Kullanıcı CSV'yi Excel'de açınca "Ä°stanbul" görür. | Excel için ek bir `utf-8-sig` kopya, ana dosya UTF-8 kalsın. K04 düzeltilince bilimsel gösterim de kalkar. |
| K25 | DÜŞÜK | `panel.py:58`, `sgk.py:219` | `kaza_g5p` "ESAW ciddi kaza tanımına en yakın" diye tanımlanmış. ESAW tanımı "3 günden fazla iş göremezlik" yani ≥4 gün. SGK kırılımında karşılığı `kaza_g4+kaza_g5p` olabilir (tablo dipnotu (1) Metaveri sayfasına yönlendiriyor). | Tanım uyuşmazlığı varsa uluslararası karşılaştırma yanlı olur. | Metaveri İK (4a) sayfası okunmalı. Gerekirse `kaza_g4p` sütunu eklenmeli (yöntem denetçisine iletildi). |

### 2.1 K01–K03 için önerilen kod

```python
def _assert_header(rows, h, spec, yil, sheet):
    """spec: {(satır_ofseti, sütun): beklenen}. Kısa sayısal etiketlerde tam eşitlik."""
    for (di, j), exp in spec.items():
        got = _cell(rows, h + di, j)
        ok = (got.split()[0] == exp) if exp.isdigit() else (exp.lower() in got.lower())
        if not ok:
            raise AssertionError(f"{yil} {sheet}: satır {h+di+1} sütun {j+1} '{exp}' bekleniyordu, '{got[:40]}'")

_BR = ["çalışır", "iş göremez", "2", "3", "4", "5+"]
KAZA_SPEC = {(0, 2): "göremezlik", (0, 17): "Meslek", (1, 2): "Erkek", (1, 8): "Kadın", (1, 14): "Toplam",
             **{(2, 2 + o): b for o, b in enumerate(_BR)}, **{(2, 8 + o): b for o, b in enumerate(_BR)},
             (2, 14): "Erkek", (2, 15): "Kadın", (2, 16): "Toplam", (2, 17): "Erkek", (2, 18): "Kadın", (2, 19): "Toplam"}
GIG_SPEC = {(0, 2): "Ayakta", (0, 12): "yatarak", (0, 22): "Toplam", (1, 2): "Erkek", (1, 7): "Kadın",
            (1, 12): "Erkek", (1, 17): "Kadın", (2, 22): "Erkek", (2, 23): "Kadın"}
SIG_SPEC = {(0, 2): "yılı içinde", (0, 8): "Geçmiş", (0, 14): "Toplam", (1, 14): "İş kazası", (1, 17): "Meslek",
            **{(2, 14 + o): b for o, b in enumerate(["Erkek", "Kadın", "Toplam", "Erkek", "Kadın", "Toplam"])}}
```

Not: `"5+(1)".split()[0]` → `"5+(1)"`. `"5+"` için alt dize karşılaştırması yeterli; tam eşitlik yalnız "2", "3", "4" için kullanılıyor.

---

## 3. Doğrulanan altın değerler (bağımsız okuma)

Yöntem: `deprem_isg` kodu **kullanılmadan** okundu. Sayfa doğrudan adıyla, satır B sütunundaki il adıyla, sütun ise başlıkta elle teyit edilen harfle bulundu. Karşılaştırma yayımlanan `data/processed/panel_il_yil.csv` ile yapıldı. Betik: `golden.py`.

| # | Kaynak hücre | Ham | Panel (CSV) | Sonuç |
|---|---|---|---|---|
| 1 | 2016 Tablo 3.2, Adana, Q (iş kazası Toplam) | 4205 | 4205 | ✅ (testte var) |
| 2 | 2016 Tablo 3.2, Ankara, T (MH Toplam) | 30 | 30 | ✅ (testte var) |
| 3 | 2023 Tablo 3.1.4 (4a), Hatay, Q | 4284 | 4284 | ✅ (testte var) |
| 4 | 2025 Tablo 3.1.4 (4a), Ankara, C+I (çalışır E+K) | 36014 | 36014 | ✅ (testte var) |
| 5 | 2021 Tablo 3.1.4 (4a), İstanbul, H+N (5+ E+K) | 28385 | 28385 | ✅ **yeni** |
| 6 | 2022 Tablo 3.1.4 (4a), Kocaeli, P (kaza K) | 7828 | 7828 | ✅ **yeni** |
| 7 | 2023 Tablo 3.1.5 (4a), Kahramanmaraş, E (ölüm T) | 61 | 61 | ✅ (testte var) |
| 8 | 2019 Tablo 3.1.5 (4a), Kocaeli, E | 41 | 41 | ✅ **yeni** |
| 9 | 2024 Tablo 3.1.5 (4a), Zonguldak, H (MH ölüm T) | 0 | 0 | ✅ **yeni** |
| 10 | 2025 Tablo 3.1.6 (4a), Adana, W+X | 96344 | 96344 | ✅ (testte var) |
| 11 | 2024 Tablo 3.1.6 (4a), Hatay, Σ M…V (yatarak) | 2167 | 2167 | ✅ **yeni** |
| 12 | 2018 Tablo 3.1.32 (4a), Adana, Q (İK Toplam blok) | 105 | 105 | ✅ (testte var) |
| 13 | 2022 Tablo 3.1.32 (4a), Zonguldak, T (MH Toplam blok) | 26 | 26 | ✅ **yeni** |
| 14 | 2020 Tablo 3.1.32 (4a), İzmir, E (İK aynı yıl T) | 1 | 1 | ✅ **yeni** |
| 15 | 2016 TABLO-1.11, Adana, C (işyeri, Toplam) | 39616 | 39616 | ✅ (testte var) |
| 16 | 2016 TABLO-1.11, Adana, D (sigortalı) | 296955 | 296955 | ✅ (testte var) |
| 17 | 2016 TABLO-1.11, Adana, D, NACE 41+42+43 | 46687 | 46687 | ✅ (testte var) |
| 18 | 2025 TABLO-1.11, Adana, D (sigortalı) | 349510 | 349510 | ✅ (testte var) |
| 19 | 2024 TABLO-1.11, İstanbul, BQ, NACE 41–43 işyeri | 41901 | 41901 | ✅ **yeni** |
| 20 | 2024 TABLO-1.11, İstanbul, sigortalı | 4512556 | 4512556 | ✅ **yeni** |
| 21 | 2019 TABLO-1.11, Hatay, BK (sigortalı) | 168446 | 168446 | ✅ **yeni** |
| 22 | 2017 TABLO-1.11, Düzce, FT (işyeri) | 8274 | 8274 | ✅ **yeni** |
| 23 | Eurostat demo_r_pjanaggr3 TR100, 2017-01-01 (İstanbul 2016 yıl sonu) | 14.804.116 | **14.804.100** | ❌ **CSV yuvarlaması (K04)** |
| 24 | Eurostat nama_10r_3gdp PPS_HAB, TR631 (Hatay), 2021 | 11300 | 11300 | ✅ **yeni** |
| 25 | TÜİK yapı izni, ruhsat bloğu 2023, Hatay | 3970 | 3970 | ✅ **yeni** |
| 26 | TÜİK yapı izni, iskân bloğu 2024, Hatay | 8457 | 8457 | ✅ **yeni** |
| 27 | TÜİK iç göç 2024, Hatay, aldığı göç | 52193 | 52193 | ✅ **yeni** |
| 28 | TÜİK iç göç 2024, Hatay, nüfus (= Eurostat 2025-01-01) | 1.562.185 | **1.562.180** | ❌ **CSV yuvarlaması (K04)** |
| 29 | SBB hasar CSV, Hatay, acil+ağır+yıkık konut | 215255 | 215255 | ✅ **yeni** |

Ek olarak 10 yılın 4 kaza tablosunda 3240 il satırının hepsinde A sütunundaki il kodu ile B sütunundaki adın verdiği plaka aynı. Eurostat JSON-stat indeks çözümü etiketten bağımsız hesapla (`geo_idx*n_time + time_idx`) doğrulandı.

**Testteki altın değerler hakkında.** 26 değerin elle okunduğu beyan ediliyor. Kontrol ettiğim 13'ü ham hücreyle birebir tutuyor. Eksikler: 2019, 2021, 2022 ve 2024 için **hiç** altın değer yok. `kaza_g2…g5p`, `gig_gun_yatarak`, `sig_mh`, `sig_ik_ayniyil`, `olum_mh`, `insaat_isyeri` ve dış verilerin hiçbiri altın değerle korunmuyor. Bu açık, K01–K03'teki sessiz kaymaları test katmanında da görünmez kılıyor. Yukarıdaki **yeni** satırlar teste doğrudan eklenebilir.

---

## 4. Modül bazında notlar (tabloda olmayan doğrulamalar)

- **`fold`/`find_sheet`.** "İ"→i ve "I"→ı→i katlaması doğru. `\s` NBSP'yi kapsıyor. Birleşik nokta (U+0307) ya da tireyle bölünmüş başlık eşleşmeyi bozar, ama bu **gürültülü** bir hata (LookupError), sessiz değil. Bugün her kalıp 10 yılda tam bir sayfa buluyor ve hepsi 4-1/a tabloları.
- **`_il_and_total_rows`.** Etiket önceliği B→A. "Toplam" ile başlamayan bir toplam satırı ("Genel Toplam") ya da İngilizce "Total" extra'ya düşer ve Σ kontrolü gürültülü biçimde kalır. `_NOTE` regex'i "Not specified" gibi bir etiketi dipnot sayar; bu da gürültülü kalır. Sessiz yanlış yol bulamadım.
- **`parse_sigortali` / `other_rows`.** `r not in code_rows` değer eşitliğiyle çalışıyor (O(n²) ama doğru; A sütunu farklı olduğundan çakışma imkânsız). `r is not total` kimlikle karşılaştırıyor, doğru. İl sütun konumu başlıktan bulunduğu için 2016–2018'deki yinelenen "Faaliyet kodu" sütunları (10, 23, 36…) sorun çıkarmıyor. İşyeri/Sigortalı kaymasını Σ il = Genel toplam kontrolü yakalıyor (mutasyonla doğrulandı). **İki ilin veri bloklarının yer değiştirmesi yakalanamaz**: bu, ancak altın değerle görülebilecek kaynak düzeyinde bir hata.
- **`_eurostat_tr_nuts3`.** Stride hesabı JSON-stat 2.0 satır-ana düzenine uygun. Diğer boyutların tek değerli olması zorunlu tutuluyor (iyi). TR NUTS3 için 2015+ dönemde durum bayrağı (`status`) yok. Yine de bayraklar hiç okunmuyor; ileride "p"/"e" bayrağı gelirse sessizce kabul edilir (DÜŞÜK).
- **`load_yapi_izni`.** Blok sınırları doğru (satır 3–85 ruhsat, 86–168 iskân). Dipnot satırlarında yıl hücresi boş olduğu için yıllık filtreye girmiyorlar. Dipnota göre 2024–2025 değerleri geçici: veri sürümü manifestoyla sabitli, ama yeniden indirme farklı değer getirir.
- **`load_hasar`.** Toplam kontrolleri el aktarımındaki tek hücreli hatayı yakalar, telafi eden çift hatayı yakalamaz. 839 doğrulandı: 164+288+89+298.
- **`panel.py`.** Bütün birleştirmeler `validate=` ile korunuyor; tek istisna `h.merge(n22)` (zararsız). `_safe_div` payda ≤0 ya da NaN ise NaN veriyor, doğru. Nüfus önceliği (Eurostat t+1 → TÜİK) 2022–2024'teki 243 il-yılda farksız (`diff<0.5`).

---

## 5. Deneyler

### 5.1 Sütun mutasyon testi (`mutate.py 2025`)
Yöntem: `find_sheet` sarmalanarak bellekteki satırlar bozuldu, sonra ayrıştırıcı çalıştırıldı.

| Mutasyon | Sonuç |
|---|---|
| kaza: 2-gün ↔ 3-gün (başlık dahil) | **SESSİZ YANLIŞ** (`kaza_g2`, `kaza_g3`) |
| kaza: 3-gün ↔ 4-gün | **SESSİZ YANLIŞ** (`kaza_g3`, `kaza_g4`) |
| kaza: çalışır ↔ kaza günü iş göremez | yakalandı (AssertionError) |
| kaza: K bloğunda 4-gün ↔ 5+ | **SESSİZ YANLIŞ** (`kaza_g4`, `kaza_g5p`) |
| kaza: E ↔ K blokları | yakalandı |
| kaza: iş kazası E ↔ K toplam | yakalandı |
| kaza: yalnız veri, MH E↔K | etkisiz (çıktıda kullanılmıyor) |
| kaza: yalnız VERİ satırlarında 2↔3 gün (başlık sağlam) | **SESSİZ YANLIŞ** |
| kaza: yalnız veri, iş kazası T ↔ MH T | yakalandı (log) |
| gig: ayakta ↔ yatarak blokları | **SESSİZ YANLIŞ** (`gig_gun_yatarak`) |
| gig: ayakta E ↔ K | yakalandı |
| sig: aynı yıl ↔ geçmiş yıllar | yakalandı |
| sig: Toplam bloğunda İK ↔ MH | yakalandı |
| sig: aynı yıl bloğunda İK ↔ MH | yakalandı |
| sig: MH K ↔ MH T | **SESSİZ YANLIŞ** (`sig_mh`) |
| ölüm: İK ↔ MH | yakalandı |
| ölüm: MH K ↔ MH T | yakalandı |
| sigortalı: İstanbul İşyeri ↔ Sigortalı | yakalandı (log, Σ genel) |
| sigortalı: İstanbul ad hücresi 1 sütun sağda | yakalandı (log) |
| sigortalı: Ankara ↔ İstanbul veri blokları | **SESSİZ YANLIŞ** (yalnız altın değerle görülebilir) |
| kaza: Toplam satırı yok | yakalandı (log → ZORUNLU) |

### 5.2 `_num` sondası
`"1.234"`→1234 ✓, `"1,234"`→**1** ✗, `"2.5"`→**25** ✗, `"12,7"`→**12** ✗, `"0,4"`→**0** ✗, `True`→1 ✗, `"1 234"`/NBSP/`"nan"`→hata ✓. Gerçek verideki dağılım: `_num`'a giren 58.490 bağlamlı hücrenin hepsi `int`, `None` sayısı 0. Bağlamsız tutarlılık hesaplarında 1321 `None` var (küçük illerde boş NACE hücreleri, 0 kabulü doğru).

---

## 6. Tekrarlanabilirlik sonuçları

| Deney | Sonuç |
|---|---|
| Hat, proje kopyasında 2 kez çalıştırıldı (orijinal çıktıyla birlikte 3 üretim) | `panel_il_yil.csv` SHA-256 üçünde de aynı: `de9ca820cd87…`. `kontrol_kaydi.csv` üçünde de aynı: `e0ff7e36…`. **Aynı makinede deterministik** ✅ |
| `reports/veri_kalite_raporu.md` | Her çalıştırmada farklı (zaman damgası, git durumu). Beklenen davranış, ama rapordaki SHA alanı K06'daki sorunu taşıyor. |
| Git'te saklanan CSV ile çalışma kopyası | Git (LF): `2b30fbe1cbd4…`; çalışma kopyası (CRLF): `de9ca820…`. Rapordaki SHA, temiz bir clone'da **yeniden üretilemez** ❌ (K06). |
| `make_manifest.py --check` | "MANIFEST uyumlu" (67 dosya) ✅. `KAYNAK.md` ve `deprem_il_hasar.csv` çalışma kopyasında LF; `.gitattributes eol=lf` ile tutarlı. |
| `pytest` (kopyada) | **49 passed**, 16,3 s ✅ |
| Ortam (`pip freeze`) | Python 3.12.6, pandas 2.2.3, numpy 2.5.5, openpyxl 3.1.5, xlrd 2.0.2, pytest 9.0.2. Sabitlenmemiş geçişli bağımlılıklar: python-dateutil 4.0.0, pytz 2026.6, tzdata 2026.6, et_xmlfile 2.0.0. pyarrow yok. |
| Yol bağımlılığı | `paths.py` `__file__`'dan çözüyor. Proje kopyası farklı bir dizinde değişiklik gerektirmeden çalıştı ✅. `yearbook_file` regex'i `B.L.M` tek karakter varsayıyor: macOS NFD dosya adlarında "Ö" iki kod noktası olduğu için gürültülü biçimde kırılır (DÜŞÜK). |
| Git'e girmeyen dosyalar | Ham Excel/xls/json/pdf (tasarım gereği, manifestoyla izleniyor). Bilgi: `external/geo/tr-cities-utf8.json` ve `nama_10r_3gdp_MIO_EUR.json` manifestoda var ama hatta kullanılmıyor. Ham verinin kalıcı bir arşivi (ör. Zenodo DOI) yok. Eurostat ve TÜİK revizyonları yeniden indirmede farklı sayılar getirir. |
| Rapordaki git alanı | `commit yok+değişiklik`: çıktılar ilk commit'ten önce üretilmiş. Hiçbir çıktı belirli bir kod sürümüne bağlanamıyor ❌ |

---

## 7. Önerilen ek testler

| # | Test | Neyi yakalar |
|---|---|---|
| T1 | **CSV gidiş-dönüş:** `build_panel()` sonucunu yaz, `pd.read_csv` ile geri oku, `assert_frame_equal(check_exact=True)` (oranlar için `rtol=1e-12`). | K04 (bugün **kalır**) |
| T2 | **Mutasyon testleri:** `mutate.py`'deki 21 senaryo pytest'e parametreli olarak taşınmalı. Her biri için `AssertionError` ya da log KALDI beklenmeli. | K01–K03 ve gelecekteki düzen değişiklikleri |
| T3 | **Yıl uyuşmazlığı:** 2024 Bölüm 3-1 dosyası `yil=2025` ile ayrıştırılınca hata vermeli. | K05 |
| T4 | **`_num` birim testleri:** `"1,234"`, `"2.5"`, `True`, `"٣"`, `float("nan")`, `"="` için hata beklenmeli. `"1.234"`→1234, `None`/`"-"`→0 ve sayaç artmalı. | K13 |
| T5 | **Sentetik JSON-stat:** boyut sırası `["time","geo","unit"]` olan, elle hesaplanmış küçük bir dosya; `_eurostat_tr_nuts3` doğru (geo, yıl, değer) üçlülerini vermeli. Tek değerli olmayan bir boyut hata vermeli. | Stride ya da indeks gerilemesi |
| T6 | **Yinelenen yıl satırı:** sentetik yapı izni tablosunda bir yıl iki kez geçince hata vermeli (bugün ortalanıyor). | K16 |
| T7 | **Doz NaN yayılımı:** bir OHAL ilinin 2022 nüfusu NaN yapılınca `build_panel` hata vermeli (bugün 0 yazıyor). | K09 |
| T8 | **Gerileme (regresyon):** yeniden üretilen CSV'nin LF baytlarıyla hesaplanan SHA'sı git'teki dosyanınkine eşit olmalı. Ya da daha esnek biçimde, git'teki CSV ile `assert_frame_equal`. | Fark edilmeden değişen çıktı |
| T9 | **Altın değer genişletme:** §3'teki 16 yeni değer eklenmeli. 2019, 2021, 2022, 2024 ve `kaza_g2…g5p`, `gig_gun_yatarak`, `sig_mh`, `olum_mh`, `insaat_isyeri`, dış veriler kapsanmalı. Her (yıl × tablo) için en az bir değer olmalı. | K01–K03 ile yıl/sütun kaymaları |
| T10 | **Manifesto testi:** `make_manifest.current()` = MANIFEST (pytest içinde). | K14 |
| T11 | **Bağımsız ulusal toplam:** SGK ulusal özet tablosundaki iş kazası, ölüm ve sigortalı toplamları = Σ81 il + ile atanmamış. | Aynı tabloya dayanan döngüsel kontrollerin ötesine geçer (K21) |
| T12 | **Sınıflama kırılması:** 41/42/43 satır etiketleri yıllar arasında aynı olmalı, değilse UYARI ve sözlükte not. | K07 |
| T13 | **Aykırı kuralı:** sentetik 3→11 ölüm sıçraması işaretlenmeli. | K11 |
