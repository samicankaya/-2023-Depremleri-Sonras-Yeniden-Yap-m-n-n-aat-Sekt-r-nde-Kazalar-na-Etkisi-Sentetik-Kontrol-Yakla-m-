# Ön-analiz planından sapmalar

Dondurulmuş plan: `docs/on_analiz_plani_v1.md` (etiket `plan-v1`). Her sapma tarih, plan bölümü, gerekçe ve
sonuca etkisiyle yazılır; plandan sonra eklenen her analiz "keşifsel" etiketi taşır.

| # | Tarih | Plan § | Sapma | Gerekçe | Etkisi |
|---|---|---|---|---|---|
| 1 | 2026-12-21 | §10.5 | "2023 göç şoku en büyük 10 il" ölçüsü tanımlandı: Donör-60 illeri \|net göç hızı 2023 − net göç hızı 2022\| (‰) büyüklüğüne göre sıralanır, ilk 10 çıkarılır | Plan ölçüyü belirtmiyordu; sağlamlık sonuçları görülmeden önce sabitlendi | Tanım netleştirmesi; birincil sonuç değişmez |
| 2 | 2026-12-21 | §10.5 | Donör leave-one-out için RI her bırakılan donörde ayrı kurulur (59 il havuzu, 11 çekilir, 10.000 çekiliş); özet tabloda 60 tahminin aralığı ve karar durumlarının dağılımı verilir | Plan RI kuralını (§10 giriş) bu analize uygulamanın biçimini yazmıyordu | Tanım netleştirmesi |
| 3 | 2026-12-21 | §5, §9 | `tahmin.imputasyon` il başına θ_i'yi de döndürür (il bazında betimsel tablo ve §10.7 eşit il ağırlıklı ortalama için) | Gerekli çıktı; tahmin değişmez (donör plasebo çekilişinde bit düzeyinde aynı, testler geçiyor) | Yok |
| 4 | 2026-12-21 | §2, §4.3 | Birincil raporda eksik kalan iki plan çıktısı eklendi: SDID ağırlıklı ön dönem farkının eğilimi ve θ_T − θ_W | Plan istiyordu, ilk raporda yoktu (tur 3a denetimi S3-01, S3-02); sonuç görüldükten sonra eklendi | Yalnız raporlama; tahminler ve karar değişmez |
| 5 | 2026-12-21 | — (plan dışı) | **Keşifsel, sonuç görüldükten sonra:** tur 3a denetçisinin plasebo çekilişlerinde θ_A ve θ_B'nin sahte grubun ön dönem eğilimine regresyonu (B = −0,0014 − 1,50·e; A = 0,0002 + 0,82·e) ve Deprem-11'in eğiliminde etkisiz bir grup için beklenen değerler (B −0,082, A +0,044) | Durum 4 sonucunun yorumu için (B'nin negatif işareti "azalma" diye okunmamalı) | Karar tablosunu değiştirmez; makalede yalnız keşifsel etiketle |
| 6 | 2026-12-22 | §9, §10 | Çok sayıda plasebo gerektiren analizlerde (tam sayım, donör LOO) A ve B imputasyonu `deprem_isg.hizli` ile hesaplanır: aynı model, aynı en çok olabilirlik çözümü, il sabit etkileri Schur tümleyeniyle elenmiş Newton | Hesap süresi (≈ 8 kat hızlı). Referansla eşitlik `tests/test_hizli.py` ve her analiz başında 20 atamada < 1e-9 olarak sınanır (dondurma öncesi dağılımlarda en büyük fark 2e-13) | Yok (sayısal olarak aynı) |
| 7 | 2026-12-22 | ek | **ML karşı-olgusal eki** (`docs/on_analiz_plani_v1_ek_ml.md`, etiket `plan-v1-ek-ml`): birincil, heterojenlik ve sağlamlık sonuçları görüldükten sonra, ML tahmini hesaplanmadan önce donduruldu | Proje bir ML projesidir (kullanıcı kararı); A–B belirsizliğinin kaynağı olan eğilim kalıcılığı sorusunu donör deneyiminden öğrenir | Birincil karar (A ∧ B) değişmez; ML sonucu ek analiz olarak raporlanır |
