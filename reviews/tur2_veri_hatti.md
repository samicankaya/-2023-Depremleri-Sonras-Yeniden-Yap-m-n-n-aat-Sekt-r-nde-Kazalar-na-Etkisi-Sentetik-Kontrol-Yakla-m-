# Denetim tur 2 — Veri hattı: hakem eylemlerinin bağımsız doğrulaması

**Denetçi:** kıdemli denetçi (resmî istatistik, tekrarlanabilir veri hattı)
**Tarih:** 2026-12-21
**Kapsam:** Tur 1 hakem eylemleri (P0/P1) ve K01–K19 kod düzeltmelerinin gerçekten ve doğru uygulanıp uygulanmadığı; panelin ham kaynağa sadakati; birincil analiz için kimlik kontrolleri; açık eylemler (H-06, H-07, H-19, H-20); Faz 2 öncesi kod riskleri. Deprem-11 için 2023 sonrası nedensel etki **hesaplanmadı**.

## 1. Girdiler

- Ham veri: `data/raw/<yıl>/` SGK İstatistik Yıllıkları 2016–2025 (Bölüm 1 ve Bölüm 3-1 / 2016'da Bölüm 3), `data/raw/MANIFEST.sha256`.
- Panel: `data/processed/panel_il_yil.csv` (810 × 60), `data/processed/kontrol_kaydi.csv`, `docs/veri_sozlugu.md`, `reports/veri_kalite_raporu.md`.
- Kod: `src/deprem_isg/{sgk,panel,checks,external,iller}.py`, `scripts/build_panel.py`, `scripts/make_manifest.py`, `tests/`.
- Tur 1: `reviews/tur1_kod.md`, `reviews/tur1_resmi_istatistik.md`, `reviews/tur1_nedensel.md`, `reviews/tur1_hakem.md`; commit'ler `7090653`, `764b52a`, `80f10e1`; `docs/on_analiz_plani.md` (taslak v0.1).

## 2. Yöntem

1. **Bağımsız okuyucu.** Depo kodu içe aktarılmadan openpyxl ile yazıldı (`<geçici-klasör>/v2/indep.py`, `compare.py`, `sample.py`, `kimlik.py`, `nat2.py`, `nace.py`, `t17.py`, `meta5–8.py`, `notes.py`). Depo kodundan farklı olarak:
   - sayfalar başlık regex'iyle değil sayfa adıyla bulundu;
   - sütunlar "5+" başlığının konumundan geriye sayılarak, satırlar A sütunundaki il koduyla seçildi;
   - Tablo 1.11'de il sütunları, 2025 Tablo 1.10'daki (kod, ad) listesinden kurulan kendi ad normalizasyonumla eşlendi.
2. **Tam sayım.** 14 değişken × 810 il-yıl = 11.340 hücre bağımsız okundu ve panelle birebir karşılaştırıldı. Değişkenler: `kaza`, `kaza_e`, `kaza_k`, `kaza_calisir`, `kaza_gun0`, `kaza_g2`, `kaza_g3`, `kaza_g4`, `kaza_g5p`, `olum`, `sigortali`, `sigortali_t111`, `isyeri`, `insaat_sigortali`.
3. **Ağırlıklı rastgele örneklem.** 35 hücre, tohum **20261221**. Kota:
   - `kaza_g5p` 12 (6'sı Deprem-11'den, 6'sı diğer illerden);
   - `sigortali` 10 (4'ü Deprem-11'den);
   - `kaza` 3, `olum` 3, `insaat_sigortali` 3, `sigortali_t111` 2, `kaza_g4` 1, `kaza_calisir` 1.

   Örneklem 10 yılın hepsini ve 24 ili kapsıyor. Her hücre dosya, sayfa ve hücre adresiyle raporlandı (Ek A).
4. **Tekrarlanabilirlik.** `make_manifest.py --check` çalıştırıldı, ardından `build_panel.py` iki kez çalıştırıldı ve SHA-256 değerleri commit'teki çıktılarla karşılaştırıldı. Testler iki biçimde koşuldu: tam takım ve yalnız commit'teki testler.
5. **Kimlik kontrolleri** bağımsız okumadan yapıldı: sütun başlıkları, toplam kimlikleri, ulusal NACE tabloları, 2018 payları, Tablo 1.10–1.11 farkları, tedavi kümeleri, sıfırlar ve il kodları.
6. **Metaveri.** Bölüm 3 "Metaveri İK (4a)" sayfası ile Bölüm 1 metaverisi ve dipnotları okundu (H-19, payda kapsamı).

**Depoya dokunulanlar.** `build_panel.py` panel, kontrol kaydı, sözlük ve raporu yeniden yazdı. Panel, kontrol kaydı ve sözlük bayt düzeyinde aynı çıktı. `reports/veri_kalite_raporu.md` yalnız üretim satırında değişti (`git diff --stat`: 1 dosya, 1 ekleme / 1 silme; zaman ve `git:` alanı). Bu dosya `git checkout` ile commit'teki hâline geri alındı. Bu rapor dışında başka depo dosyası değiştirilmedi.

**Eşzamanlılık notu.** Denetim sırasında depoya bu denetimin dışında izlenmeyen dosyalar eklendi: `src/deprem_isg/tahmin.py`, `scripts/plasebo_guc.py`, `tests/test_tahmin.py`, `reports/guc_mde.md`. `requirements.txt` de değişti (scipy, statsmodels, patsy). Panel derlemesi bu dosyalardan önce tamamlandı ve onları içe aktarmıyor. Bu dosyalar denetlenmedi.

## 3. Hüküm

**Veri hattı, birincil analiz için Faz 2'ye hazır (koşullu).** Birincil analiz: θ_T, `kaza_g5p` / `sigortali`, Deprem-11 ile Donör-60 karşılaştırması.

- Birincil sonuç ve payda ham kaynağa birebir sadık: 11.340 / 11.340 hücre ve 35 / 35 örneklem hücresi eşit.
- Panel deterministik: SHA-256 `d6325c2cbf0652f792782548d501625700cd5323859014f31c9822969c930d5a`. İki yeniden üretimde de aynı, commit'tekiyle de aynı.
- Testler temiz: commit'teki 87 test geçti. Tam takım (doctest ve izlenmeyen `test_tahmin.py` dahil) 103 / 103 geçti.
- H-01, H-02, H-03, H-09 doğru uygulanmış. H-08 işlevsel olarak doğru.
- **P0 bulgu yok.**

Plan dondurulmadan önce kapanması gereken dört **P1** konu var:

- **(a) H-06 uygulanmamış.** θ_W verisi panelde yok. Ayrıca yeni bir bulgu var: Bölüm 3'ün NACE kaza tabloları **2024'te** Rev.2.1'e geçmiş, Tablo 1.11 ise 2025'te. Yani θ_W'nin payı ile paydası 2024'te farklı sınıflamada.
- **(b) H-07 uygulanmamış.** Deprem-11'de stajyer + çırak / zorunlu oranı 2019–2022 arasında %12,8'den %21,4'e çıkıyor; Donör-60'ta %9,3'ten %10,7'ye. Pay bu grupları içeriyorsa bu fark ön dönem eğilimine karışır.
- **(c) 2018 dışlaması yalnız oranda.** `kaza_g5p` ham sayımı 2018'de dolu. Poisson modeli sayım + offset kullanacağı için tahmin kodunda zorunlu bir filtre ve test gerekiyor.
- **(d) H-04 kısmi.** `nace_rev_b1` yıla göre sabit kodlanmış. Etiket değişimi UYARI üretmiyor ve 2024 Bölüm 3 geçişi işaretli değil. Planın §8.4 gerekçesi `kaza_g5p` için geçersiz: il kaza tablosu NACE'ye bağlı değil.

## 4. Doğrulama tablosu

| ID | İddia / kontrol | Sonuç | Karar |
|---|---|---|---|
| V2-01 | Ham veri bütünlüğü (K14) | `make_manifest.py --check` → "MANIFEST uyumlu". `build_panel.py` önce manifestoyu doğruluyor; yeniden yazmak için `--write` gerekiyor. | DOĞRULANDI |
| V2-02 | Tekrarlanabilirlik (K06, H-10) | İki ardışık derlemede panel SHA aynı (`d6325c2c…`) ve commit'tekine eşit. `kontrol_kaydi.csv` `49e57457…` ve `veri_sozlugu.md` `ea434538…` da aynı. CSV'de CR yok, `e+` gösterimi yok. Commit'teki rapor `git: 764b52a` (temiz). Benim derlememde `80f10e1+değişiklik` yazdı, çünkü `_git()` izlenmeyen dosyaları (`makale/` vb.) da kirli sayıyor (bkz. A-09). | DOĞRULANDI |
| V2-03 | Testler | Commit'teki testler (`--ignore tests/test_tahmin.py`, doctest'siz): **87 passed**. Tam takım (`pytest.ini`: doctest dahil, izlenmeyen `test_tahmin.py` dahil): **103 / 103 geçti**, çıkış kodu 0. | DOĞRULANDI |
| V2-04 | Rastgele hücre örneklemi (35 hücre, tohum 20261221; `kaza_g5p` ve `sigortali` ağırlıklı) | 35 / 35 eşit (Ek A) | DOĞRULANDI |
| V2-05 | Tam sayım: 14 değişken × 810 = 11.340 hücre | 0 fark, 0 eksik. Kapsam: `kaza*`, `olum`, `sigortali`, `sigortali_t111`, `isyeri`, `insaat_sigortali`. | DOĞRULANDI |
| V2-06 | `kaza_g5p` = "5+" sütunu, yıllara göre | 2016 Tablo 3.2, 2017 Tablo 3.1.5 (4a), 2018–2025 Tablo 3.1.4 (4a). Başlık sırası her yıl aynı: Kaza günü (çalışır), Kaza günü (iş göremez), 2, 3, 4, 5+(1). Erkek "5+" H sütununda, Kadın N sütununda. Panel = H + N, 810 / 810. | DOĞRULANDI |
| V2-07 | çalışır + gün0 + g2 + g3 + g4 + g5p = kaza; E + K = T | Bağımsız okumada 810 / 810. Başka kırılım sütunu yok; il tablosunda kaza toplamı tam bu altı kırılımın toplamı. | DOĞRULANDI |
| V2-08 | H-09 bağımsız ulusal toplam | Bütün yıllarda NACE tablosu Toplam = Σ 2 haneli bölüm satırları = Σ 81 il. Tablolar: Tablo 3.1.1 (4a) ve 3.1.2 (4a); 2016'da Tablo 3.1 ve 3.18. Tek istisna 2017 kaza: il tablosunda "Bilinmeyen" 3 kişi (359.653 = 359.650 + 3). **Ek bulgu:** "5+" sütunu da birebir tutuyor (ör. 2016 100.519; 2023 166.870; 2025 168.607); bu, birincil sütunun kimliğini ikinci bir tablodan teyit ediyor. Kod (`check_ulusal`) yalnız kaza ve ölüm genel toplamını sınıyor, 5+'yı sınamıyor. | DOĞRULANDI (öneri A-05) |
| V2-09 | H-01 revize payda | 2025 yıllığı Tablo 1.10 (`TABLO-1.10`, Zorunlu sigortalı bloğu M–V sütunları). Σ2016 = 13.415.843; Σ2017 = 14.477.817; Adana 2016 = 291.988 (hücre M8). Tablo 1.11 − Tablo 1.10 farkı: 2016'da 359.345 (81 ilin hepsinde, en büyüğü 131.277); 2017'de 0; 2018'de 2 ilde ±2; 2019–2025'te 0. Bağımlı oranlar yeniden hesaplandı: `kaza_g5p_100k` için maks. fark 4,5·10⁻¹³. Kod 1.10 = 1.11 eşitliğini yalnız 2019+ için sınıyor; veri 2017'de de eşit (A-09). | DOĞRULANDI |
| V2-10 | H-02 tedavi ve donör kümeleri | `deprem11` = 11 il (Adana, Adıyaman, Diyarbakır, Elazığ, Gaziantep, Hatay, Kahramanmaraş, Kilis, Malatya, Osmaniye, Şanlıurfa). `ohal10` = 10 il ⊂ `deprem11`; Elazığ yalnız `deprem11`'de. `komsu1` = Batman, Bingöl, Erzincan, Kayseri, Mardin, Mersin, Muş, Niğde, Sivas, Tunceli. Bu liste 11 ilin kara sınırı komşularının birleşimiyle elle karşılaştırıldı ve tutuyor. Donör-60 = 81 − 11 − 10 = **60 il**: plakalar 3–11, 13–20, 22, 25, 26, 28–30, 32, 34–37, 39–43, 45, 48, 50, 52–57, 59–61, 64–71, 73–78, 81. Göstergeler il içinde zamanla sabit. `tedavi` = `deprem11` × `sonrasi`; `kismi_tedavi` = 11 il-yıl. RG 32098 birincil kaynağını bu turda yeniden açmadım. | DOĞRULANDI |
| V2-11 | H-03 2018 kırılımı | Ulusal "çalışır" payı 2018'de %80,6; diğer yıllar %51,1–61,1. 5+ payı 2018'de %13,2; diğerleri %22,0–35,1. İl medyanı "çalışır" 0,82; diğer yıllar 0,56–0,66. Ulusal 5+ hızı 2018'de 400 / 100 bin; diğer yıllar 746–1.017. NACE tablosunda da aynı kırılma var (2018 5+ = 56.975), yani il tablosuna özgü değil. Panelde `siddet_kirilim` yalnız 2018 = 1; `kaza_g5p_100k` ve `gig_gun_kaza` 2018'de 81 NA, diğer yıllarda NA yok. Ham `kaza_g*` korunmuş. | DOĞRULANDI (risk A-03) |
| V2-12 | H-04 / K07 NACE Rev.2.1 | Tablo 1.11 2016–2024'te 88 bölüm; 2025'te 87 bölüm, 45 yok, 41 "İkamet amaçlı olan ve ikamet amaçlı olmayan binaların inşaatı". `nace_rev_b1` 2025'te 2.1, diğer yıllarda 2.0. **Ancak:** (i) değer `np.where(yil>=2025, …)` ile sabit kodlanmış, veriden türetilmiyor; (ii) etiketler yalnız BİLGİ kaydına yazılıyor, değişince UYARI yok; (iii) hakemin istediği ulusal NACE 68 bilgi kaydı raporda yok; (iv) **Bölüm 3 NACE kaza ve ölüm tabloları 2024'te Rev.2.1'e geçmiş** (87 bölüm, 45 yok, 41 yeniden adlandırılmış) ve bu hiçbir yerde işaretli değil. `kaza_g5p`'yi etkilemez; θ_W'yi (H-06) etkiler. | KISMEN |
| V2-13 | H-08 4 komşu il kura konutu | `deprem_il_hasar.csv` 4 ili içeriyor (Bingöl 89, Kayseri 288, Sivas 164, Tunceli 298). Kodda 839 sabiti yok. Σ `kura_konut` (2023) = 433.667. Hakemin `donor_disi` bayrağı eklenmemiş, ama dört il de `komsu1`'de olduğu için Donör-60'ın dışında; işlevsel olarak eşdeğer. Sözlükte başlık hâlâ "yalnız OHAL illeri; diğerleri 0" diyor ve "zamanla sabit" notu yalnız kod yorumunda. Bu 4 ilde `hasar_*` = 0 aslında "SBB raporunda yok" anlamında. | KISMEN (işlevsel DOĞRULANDI) |
| V2-14 | İl kodu ve ad eşleşmesi, 81 il | 10 yılın kaza tablosunda A sütunu kodu ve B sütunu adı panelle eşleşti (0 uyuşmazlık). Tablo 1.11 il başlıkları her yıl 81 / 81 eşlendi; 2016'daki baştaki boşluklar gibi biçim farkları dışında ad değişikliği yok. `nuts3` 81 benzersiz; Deprem-11 kodları elle doğrulandı (TR621, TRC12, TRC22, TRB12, TRC11, TR631, TRB11, TR632, TRC21, TRC13, TR633). | DOĞRULANDI |
| V2-15 | Sıfır ve eksik değerler | `kaza`, `kaza_g5p`, `sigortali`, `insaat_sigortali`: sıfır yok. `olum`: 18 sıfır hücre, 9 ilde (Bingöl, Bitlis, Elazığ, Hakkari, Kars, Tunceli, Bayburt, Ardahan, Kilis); Poisson için sorun değil. En küçük `kaza_g5p` (2018 hariç) 7; 10'un altında 4 il-yıl var. SGK çekirdek değişkenlerinde NA yok. | DOĞRULANDI |
| V2-16 | K01–K06, K09–K14, K16–K19 kod düzeltmeleri | Kod okumasıyla: her okunan sütunun etiketi doğrulanıyor (`KAZA_SPEC`, `GIG_SPEC`, `SIG_SPEC`); başlık yılı kontrolü var; il kodu ile ad çapraz kontrol ediliyor; `_num` katı; formül hücresi ve boş il hücresi KALDI sayılıyor; LF ve tam hassasiyetle yazılıyor; sayım sütunları `Int64`; kontrol kayıtları KONTROL / BİLGİ olarak ayrılmış; aykırı kural simetrik; `pivot` kullanılıyor; nüfus örtüşmesi ≥ 3 × 81; `wb.close()` çağrılıyor. Mutasyon ve gidiş-dönüş testleri takımda var ve geçiyor. | DOĞRULANDI |
| V2-17 | K07, K08, K15 | K07: bkz. V2-12. K08: Ek-9 2016 notu sözlükte yok (H-20). K15: `requirements.lock` yok. Ortamda sabitlenmemiş paketler var (`python-dateutil`, `tzdata`, `pytz`, `formulaic`, `narwhals`, `wrapt` …) ve denetim sırasında ortam değişti. | KISMEN |
| V2-18 | H-19 ESAW eşlemesi | Bölüm 3 "Metaveri İK (4a)" Tablo 2 (ESAW özeti): kazadan sonraki 5. gün işe dönen için raporlu gün sayısı "4", ESAW'a dahil; 6. gün ve sonrası "5 veya daha fazla", dahil; kaza günü ile 1–4. gün dahil değil. SGK'nın "4" ve "5+" sütun etiketleri bu terimlerle aynı. "5+" başlığındaki dipnot (1) bu sayfaya gönderiyor. Bu durumda ESAW karşılığı büyük olasılıkla `kaza_g4 + kaza_g5p`; ulusal g4 payı %1,6–2,1, yani g5p'nin yaklaşık %5–9'u kadar. Sözlükteki "ESAW ciddi kaza tanımına en yakın kırılım" ifadesi yanıltıcı. SGK'nın sütunları bu kurala göre saydığı açıkça yazmıyor. | KISMEN |
| V2-19 | Payda ve pay kapsamı | Bölüm 1 metaverisi: "Zorunlu: Stajyer, kursiyer, çırak, yurtdışı topluluk ve diğer sigortalılar hariç". Yani payda bu grupları içermiyor; Tablo 1.7 2017–2025 "Zorunlu" = `sigortali`, 81 / 81. Pay için metaveri yalnız "4/1-a kapsamındaki sigortalıların geçirdiği iş kazaları" diyor; stajyer ve çırakların dahil olup olmadığı yazmıyor. Sözlükteki "Aralık" referans ayı metaveride geçmiyor. | DOĞRULANAMADI (pay kapsamı, referans ayı) |
| V2-20 | Plan §8.4 "2025 hariç (NACE Rev.2.1)" | İl kaza tablosu NACE'ye bağlı değil, bu yüzden `kaza_g5p` ve `sigortali` kırılmadan etkilenmez. Etkilenenler `insaat_payi` (2025) ile θ_W'nin payı (2024–2025) ve paydası (2025). Gerekçe yeniden yazılmalı. | KISMEN |

## 5. Açık eylemler

| ID | Önem | Eylem | Gerekçe / kanıt | Ne zaman |
|---|---|---|---|---|
| A-01 (H-06) | P1 | θ_W verisini ayrıştır: ulusal sektör × yıl kaza, 5+ ve ölüm; il × sektör sigortalı payları. **Kaynaklar:** **Pay:** Bölüm 3-1 (4a), sayfa `Tablo 3.1.1 (4a)` (2016: Bölüm 3, `Tablo 3.1`), başlık "…İş Kazası Geçiren veya Meslek Hastalığına Tutulan Sigortalı Sayılarının Ekonomik Faaliyet ve Cinsiyete Göre Dağılımı". 2 haneli bölüm satırları A sütununda "41-Bina inşaatı" biçiminde, B ve C boş. Sütunlar: Erkek D–I ve Kadın J–O (çalışır, iş göremez, 2, 3, 4, 5+); Toplam E/K/T P–R. Ölüm: `Tablo 3.1.2 (4a)` (2016: `Tablo 3.18`), F sütunu. **Payda:** Bölüm 1, sayfa `TABLO-1.11`, "…İş Yerleri ile Zorunlu Sigortalıların Faaliyet Grubu ve İle Göre Dağılımı". 88 bölüm (2025'te 87) × 81 il × (işyeri, sigortalı); son sütun "Genel toplam". Hakemin hedef değerleri tutuyor: Σ sektör ölümü 2023 = 1.966; inşaat ölümü 2022 = 422, 2024 = 552. Ayrıca bağımsız okumayla inşaat 5+ 2023 = 19.210 bulundu. | **Rev. uyuşmazlığı:** Bölüm 3 2024'te Rev.2.1, Tablo 1.11 2025'te. Hakemin grupları (inşaat 41–43, madencilik, imalat, ulaştırma, diğer) 45'in kalkmasına dayanıklı. 41.10'un 68.12'ye taşınması 2024–2025'te inşaat payını yaklaşık %1 düşürür; not edilmeli. 2016 Tablo 1.11 stajyer içerdiği için 2016 sektör payları kullanılmamalı. | Plan dondurmadan önce sektör grupları ve Rev eşlemesi plana yazılmalı. Ayrıştırma θ_W tahmininden önce. θ_T için engel değil. |
| A-02 (H-07, H-11d) | P1 | Tablo 1.7'yi (`TABLO-1.7`, "Aktif Sigortalıların İl ve Sigortalılık Türüne Göre Dağılımı") 2019–2025 için ayrıştır: Zorunlu (II + III; Uzun vade + Ek-9), Stajyer ve kursiyer (IV), Çırak (V). 2016–2018'de stajyer ayrı sütun değil; 2016 "Çırak" 1.170.080 ve tanımı farklı. | Stajyer + çırak / zorunlu oranı 2019→2022: Deprem-11 %12,8 → %21,4; Komşu-10 %11,4 → %17,9; Donör-60 %9,3 → %10,7. 2023–2025'te sırasıyla %18,9 / %18,1 / %17,8. Pay bu grupları içeriyorsa farklı bir maruziyet eğilimi `kaza_g5p` ön dönem eğilimini açıklayabilir. Bu betimsel bir gözlemdir, etki tahmini değildir. | Dondurmadan önce: plan §8.3 ve §10 somutlaştırılmalı. SGK sorusu (H-11d) açık. |
| A-03 | P1 | Tahmin kodunda 2018 dışlaması zorunlu olsun: model verisinde `siddet_kirilim == 1` satırı kalmadığını sınayan bir test (ya da panelde 2018 `kaza_g*` için ayrı NA'lı analiz sütunu). | Ham `kaza_g5p` 2018'de dolu. Poisson sayım + offset modeli bu satırları sessizce kullanabilir. 2018 5+ hızı diğer yılların yarısı kadar. | Faz 2'nin ilk tahmininden önce. |
| A-04 (H-04) | P1 | `nace_rev_b1`'i veriden türet (bölüm sayısı ve 41 etiketi). Bölüm 3 için ayrı bir bayrak ya da bilgi kaydı ekle (2024–2025 = Rev.2.1). 41/42/43/45/68 etiketleri değişince UYARI üret; ulusal 68 serisini rapora ekle. Plan §8.4 gerekçesini düzelt. | V2-12, V2-20 | Dondurmadan önce (plan metni); kod Faz 2 başında. |
| A-05 (H-09+) | P2 | `check_ulusal`'a `kaza_g5p` ("5+" E + K) ve Σ bölüm = Toplam kontrolünü ekle. | Birincil sütunun kimliğini ikinci bir tablodan otomatik korur; bugün elle doğrulandı (V2-08). | Faz 2 sırasında. |
| A-06 (H-19) | P2 | Sözlük tanımını düzelt: `kaza_g5p` = "5+ raporlu gün". ESAW (≥ 4 gün) karşılığı `kaza_g4 + kaza_g5p` olarak, Metaveri İK Tablo 2 kaynak gösterilerek yazılsın. İsteğe bağlı: `kaza_g4p` sağlamlık sonucu. | V2-18 | Dondurmadan önce (yalnız sözlük ve plan metni). |
| A-07 (H-20, K15) | P2 | `requirements.lock` (pip freeze ya da hash'li), `requires-python`, Excel için utf-8-sig kopya, Ek-9 2016 notu. | Ortam denetim sırasında değişti (scipy, statsmodels, patsy ve bağımlılıkları); doğrudan olmayan bağımlılıklar sabitlenmemiş. | Faz 2 sonuçları raporlanmadan önce. Lock dosyası hemen alınmalı. |
| A-08 | P2 | Sözlük düzeltmeleri: (i) `sigortali` "Aralık" ifadesi kaynakta yok, "referans ayı doğrulanamadı" yazılmalı; (ii) deprem bölüm başlığı güncel değil; (iii) "zamanla sabit, yıllar boyunca toplanmaz" notu sözlüğe taşınmalı; (iv) 4 komşu ilde `hasar_*` = 0 "raporda yok" anlamında; (v) 2016 `insaat_payi` için pay stajyer içeriyor, payda içermiyor. | V2-13, V2-19 | Dondurmadan önce. |
| A-09 | P2 | Küçük kod sağlamlaştırmaları: `_git()` izlenmeyen dosyaları saymasın (`--untracked-files=no`); Tablo 1.10 = 1.11 eşitliği 2017+ için sınansın (2018'de ±2 toleransla); rapor LF ile yazılsın; kod özeti analiz dışı betikleri de karıştırıyor (`tahmin.py`, `plasebo_guc.py`), yalnız hat modüllerine daraltılabilir. | V2-02, V2-09 | Faz 2 sırasında. |
| A-10 (H-05) | P2 | Depoda izlenmeyen tahmin kodu belirdi (`tahmin.py`, `plasebo_guc.py`, `guc_mde.md`). Plan dondurulmadan Deprem-11 için 2023 sonrası tahmin üretilmemeli. Güç ve MDE için plasebo çalışması plan §5 gereği uygun. | Eşzamanlılık notu (§2) | Sürekli. |

**H-19 ve H-20 için değerlendirme:** Faz 2'yi engellemiyorlar. Ancak sözlük düzeltmeleri (A-06, A-08) planla birlikte dondurulacağı için dondurmadan önce yapılmalı. `requirements.lock` hemen alınmalı, çünkü ortam denetim sırasında değişti.

## Ek A — Rastgele hücre örneklemi (tohum 20261221, 35 / 35 eşit)

Dosyalar `data/raw/<yıl>/` altındaki Bölüm 3-1 (4a) dosyası (2016: Bölüm 3) ile Bölüm 1 dosyasıdır. `sigortali` tüm yıllar için 2025 Bölüm 1 dosyasından okundu.

| Değişken | Yıl | İl | Sayfa | Hücre | Ham | Panel |
|---|---|---|---|---|---|---|
| kaza_g5p | 2016 | 44 Malatya | Tablo 3.2 | H54+N54 | 348 | 348 |
| kaza_g5p | 2023 | 79 Kilis | Tablo 3.1.4 (4a) | H85+N85 | 125 | 125 |
| kaza_g5p | 2016 | 79 Kilis | Tablo 3.2 | H89+N89 | 30 | 30 |
| kaza_g5p | 2023 | 80 Osmaniye | Tablo 3.1.4 (4a) | H86+N86 | 686 | 686 |
| kaza_g5p | 2021 | 21 Diyarbakır | Tablo 3.1.4 (4a) | H27+N27 | 574 | 574 |
| kaza_g5p | 2022 | 31 Hatay | Tablo 3.1.4 (4a) | H37+N37 | 1427 | 1427 |
| kaza_g5p | 2016 | 78 Karabük | Tablo 3.2 | H88+N88 | 849 | 849 |
| kaza_g5p | 2019 | 36 Kars | Tablo 3.1.4 (4a) | H42+N42 | 42 | 42 |
| kaza_g5p | 2019 | 38 Kayseri | Tablo 3.1.4 (4a) | H44+N44 | 3118 | 3118 |
| kaza_g5p | 2017 | 74 Bartın | Tablo 3.1.5 (4a) | H80+N80 | 405 | 405 |
| kaza_g5p | 2016 | 65 Van | Tablo 3.2 | H75+N75 | 73 | 73 |
| kaza_g5p | 2018 | 69 Bayburt | Tablo 3.1.4 (4a) | H75+N75 | 28 | 28 |
| sigortali | 2019 | 23 Elazığ | TABLO-1.10 (2025) | P30 | 66764 | 66764 |
| sigortali | 2018 | 63 Şanlıurfa | TABLO-1.10 (2025) | O70 | 145245 | 145245 |
| sigortali | 2020 | 63 Şanlıurfa | TABLO-1.10 (2025) | Q70 | 156533 | 156533 |
| sigortali | 2020 | 44 Malatya | TABLO-1.10 (2025) | Q51 | 111628 | 111628 |
| sigortali | 2020 | 62 Tunceli | TABLO-1.10 (2025) | Q69 | 9313 | 9313 |
| sigortali | 2018 | 28 Giresun | TABLO-1.10 (2025) | O35 | 52862 | 52862 |
| sigortali | 2016 | 73 Şırnak | TABLO-1.10 (2025) | M80 | 32349 | 32349 |
| sigortali | 2025 | 13 Bitlis | TABLO-1.10 (2025) | V20 | 39982 | 39982 |
| sigortali | 2018 | 18 Çankırı | TABLO-1.10 (2025) | O25 | 26582 | 26582 |
| sigortali | 2019 | 61 Trabzon | TABLO-1.10 (2025) | P68 | 116044 | 116044 |
| kaza | 2021 | 41 Kocaeli | Tablo 3.1.4 (4a) | Q47 | 34239 | 34239 |
| kaza | 2016 | 20 Denizli | Tablo 3.2 | Q26 | 5699 | 5699 |
| kaza | 2023 | 74 Bartın | Tablo 3.1.4 (4a) | Q80 | 1800 | 1800 |
| olum | 2020 | 78 Karabük | Tablo 3.1.5 (4a) | E83 | 2 | 2 |
| olum | 2022 | 36 Kars | Tablo 3.1.5 (4a) | E41 | 2 | 2 |
| olum | 2019 | 38 Kayseri | Tablo 3.1.5 (4a) | E43 | 25 | 25 |
| insaat_sigortali | 2018 | 30 Hakkari | TABLO-1.11 | BP44+BP45+BP46 | 4161 | 4161 |
| insaat_sigortali | 2024 | 36 Kars | TABLO-1.11 | BV46+BV47+BV48 | 3327 | 3327 |
| insaat_sigortali | 2016 | 75 Ardahan | TABLO-1.11 | FH44+FH45+FH46 | 2254 | 2254 |
| sigortali_t111 | 2018 | 20 Denizli | TABLO-1.11 | AU96 | 188845 | 188845 |
| sigortali_t111 | 2021 | 36 Kars | TABLO-1.11 | BV98 | 24753 | 24753 |
| kaza_g4 | 2018 | 29 Gümüşhane | Tablo 3.1.4 (4a) | G35+M35 | 0 | 0 |
| kaza_calisir | 2024 | 38 Kayseri | Tablo 3.1.4 (4a) | C44+I44 | 9382 | 9382 |

## Ek B — Ulusal seriler (bağımsız okuma, Σ 81 il)

| Yıl | kaza | 5+ (il = NACE tablosu) | sigortalı (Tablo 1.10) | ölüm | 5+ payı % | inşaat kaza / 5+ / ölüm (NACE 41–43) |
|---|---|---|---|---|---|---|
| 2016 | 286.068 | 100.519 | 13.415.843 | 1.405 | 35,1 | 44.552 / 14.998 / 496 |
| 2017 | 359.650 (+3 bilinmeyen) | 118.410 | 14.477.817 | 1.633 | 32,9 | 62.802 / 18.565 / 587 |
| 2018 | 430.985 | 56.975 | 14.229.170 | 1.541 | 13,2 | 77.157 / 9.130 / 591 |
| 2019 | 422.463 | 112.802 | 14.314.313 | 1.147 | 26,7 | 47.701 / 11.978 / 368 |
| 2020 | 384.262 | 113.368 | 15.203.423 | 1.231 | 29,5 | 44.304 / 12.850 / 347 |
| 2021 | 511.084 | 151.180 | 16.169.679 | 1.382 | 29,6 | 58.107 / 17.060 / 386 |
| 2022 | 588.823 | 162.842 | 17.332.991 | 1.517 | 27,7 | 64.184 / 17.929 / 422 |
| 2023 | 681.401 | 166.870 | 16.406.420 | 1.966 | 24,5 | 82.111 / 19.210 / 552 |
| 2024 | 733.646 | 168.654 | 16.602.868 | 1.897 | 23,0 | 86.736 / 19.791 / 552 (Rev.2.1) |
| 2025 | 766.039 | 168.607 | 16.943.851 | 1.931 | 22,0 | 81.977 / 18.807 / 586 (Rev.2.1) |

Not: 5+ payı 2019'dan sonra düzenli düşüyor (%26,7 → %22,0). Bu bir kırılma değil, eğilimdir; birincil sonucun ulusal düzeyde de değiştiğini gösterir. Yıl sabit etkileri bunu soğurur.
