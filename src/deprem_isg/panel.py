"""İl × yıl analiz paneli (81 il × 2016–2025 = 810 satır).

Değişken sözlüğü `VARIABLES` tek doğruluk kaynağıdır: sütun sırası, veri sözlüğü belgesi
(docs/veri_sozlugu.md) ve tip kontrolleri buradan üretilir.

Tasarım kararları (gerekçeleri docs/veri_sozlugu.md'de):
* Oranların ana paydası SGK 4/1-a zorunlu sigortalı sayısıdır; seri güncel yıllığın revize
  Tablo 1.10'undan gelir (2016 Tablo 1.11 değeri stajyer/kursiyer içerir; `sigortali_t111`).
* Nüfus = yıl sonu (31 Aralık). Eurostat 1 Ocak değeri bir yıl geri kaydırılır; Eurostat'ta
  bulunmayan son yıl için TÜİK ADNKS (iç göç tablosu) kullanılır.
* Tedavi: 6 Şubat 2023 depremlerinden etkilenen 11 il (`deprem11`; kullanıcı kararı). Resmî OHAL
  kararı (CK 6785) 10 il içerir, Elazığ yoktur (`ohal10`, sağlamlık). Sonrası 2023–2025; 2023 kısmi
  tedavi yılıdır (deprem 37. günde) ve `kismi_tedavi` ile işaretlenir.
* Bilinen kırılmalar sütunlarla işaretlenir: `siddet_kirilim` (2018 iş göremezlik süresi kırılımı),
  `nace_rev_b1` (Tablo 1.11 sınıflaması; 2025 = Rev.2.1).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from .external import load_eurostat, load_hasar, load_ic_goc, load_yapi_izni
from .iller import load_iller
from .sgk import ParseLog, parse_all

DEPREM_YILI = 2023
SIDDET_KIRILIM_YILI = 2018   # denetim tur 1, R-03


@dataclass(frozen=True)
class Var:
    ad: str
    tanim: str
    birim: str
    kaynak: str
    grup: str


V = Var
VARIABLES: list[Var] = [
    # kimlik
    V("plaka", "İl plaka kodu", "kod", "SGK / config/iller.csv", "kimlik"),
    V("il", "İl adı", "metin", "SGK", "kimlik"),
    V("nuts3", "NUTS3 bölge kodu (TR'de il = NUTS3)", "kod", "Eurostat", "kimlik"),
    V("yil", "Takvim yılı (referans dönemi)", "yıl", "—", "kimlik"),
    # tedavi
    V("deprem11", "Tedavi grubu: 6 Şubat 2023 depremlerinden etkilenen 11 il (Adana, Adıyaman, Diyarbakır, Elazığ, Gaziantep, Hatay, Kahramanmaraş, Kilis, Malatya, Osmaniye, Şanlıurfa)", "0/1", "config/iller.csv (kullanıcı kararı 2026-12-18)", "tedavi"),
    V("ohal10", "Resmî OHAL ili (CK 6785, RG 08.02.2023/32098; 10 il, Elazığ yok) — sağlamlık", "0/1", "Resmî Gazete 32098", "tedavi"),
    V("komsu1", "Tedavi grubuna sınır komşusu, tedavi dışı il (10 il; donör havuzundan çıkarılması önerilir)", "0/1", "OSM il sınırları (scripts/make_iller.py)", "tedavi"),
    V("sonrasi", "Deprem sonrası dönem (yil ≥ 2023)", "0/1", "türetilmiş", "tedavi"),
    V("tedavi", "deprem11 × sonrasi", "0/1", "türetilmiş", "tedavi"),
    V("kismi_tedavi", "2023 yılı ve deprem11 ili (deprem 6 Şubat; yılın ~%90'ı tedavi sonrası)", "0/1", "türetilmiş", "tedavi"),
    V("siddet_kirilim", "2018: SGK il tablosunda iş göremezlik süresi kırılımı tutarsız ('çalışır' payı %81, 5+ gün payı %13; diğer yıllar %51–61 / %22–35). kaza_g*, gig_gun* bu yılda karşılaştırılamaz", "0/1", "denetim tur 1 (R-03)", "tedavi"),
    V("nace_rev_b1", "Tablo 1.11 sınıflaması: 2 = NACE Rev.2, 2.1 = Rev.2.1 (2025; 41.10 'yapı projelerinin geliştirilmesi' 68.12'ye taşındı, ulusal inşaatın ≈%0,9'u)", "sürüm", "SGK Yıllık Tablo 1.11; denetim tur 1 (K07/H-04)", "tedavi"),
    # SGK sonuç değişkenleri (sayımlar)
    V("kaza", "İş kazası geçiren 4/1-a sigortalı sayısı", "kişi", "SGK Yıllık, il×cinsiyet iş kazası tablosu", "sgk_sayim"),
    V("kaza_e", "İş kazası — erkek", "kişi", "aynı", "sgk_sayim"),
    V("kaza_k", "İş kazası — kadın", "kişi", "aynı", "sgk_sayim"),
    V("kaza_calisir", "Kaza günü işe devam eden (iş göremezlik yok)", "kişi", "aynı", "sgk_sayim"),
    V("kaza_gun0", "Yalnız kaza günü iş göremez", "kişi", "aynı", "sgk_sayim"),
    V("kaza_g2", "2 gün iş göremez", "kişi", "aynı", "sgk_sayim"),
    V("kaza_g3", "3 gün iş göremez", "kişi", "aynı", "sgk_sayim"),
    V("kaza_g4", "4 gün iş göremez", "kişi", "aynı", "sgk_sayim"),
    V("kaza_g5p", "5+ gün iş göremez (ESAW 'üç günden uzun' tanımı kaza_g4 + kaza_g5p'ye karşılık gelir; 5+ ondan %4–9 dar)", "kişi", "aynı", "sgk_sayim"),
    V("olum", "Yıl içinde iş kazası sonucu ölen", "kişi", "SGK Yıllık, il ölüm tablosu", "sgk_sayim"),
    V("olum_e", "İş kazası ölümü — erkek", "kişi", "aynı", "sgk_sayim"),
    V("olum_k", "İş kazası ölümü — kadın", "kişi", "aynı", "sgk_sayim"),
    V("gig_gun", "İş kazası kaynaklı toplam geçici iş göremezlik süresi (ayakta+yatarak)", "gün", "SGK Yıllık, il geçici iş göremezlik tablosu", "sgk_sayim"),
    V("gig_gun_yatarak", "Geçici iş göremezlik — hastanede yatarak", "gün", "aynı", "sgk_sayim"),
    V("sig_ik", "Yıl içinde iş kazası nedeniyle sürekli iş göremezlik geliri bağlanan (kaza yılı fark etmeksizin)", "kişi", "SGK Yıllık, il sürekli iş göremezlik tablosu", "sgk_sayim"),
    V("sig_ik_ayniyil", "…bunlardan kazası aynı yıl olanlar", "kişi", "aynı", "sgk_sayim"),
    V("mh", "Meslek hastalığına tutulan (yalnız ile atanabilenler)", "kişi", "SGK Yıllık", "sgk_sayim"),
    V("olum_mh", "Meslek hastalığı sonucu ölen", "kişi", "SGK Yıllık", "sgk_sayim"),
    V("sig_mh", "Yıl içinde meslek hastalığı nedeniyle sürekli iş göremezlik geliri bağlanan", "kişi", "SGK Yıllık", "sgk_sayim"),
    # SGK maruziyet
    V("sigortali", "4/1-a zorunlu sigortalı sayısı (revize seri; ana payda; referans ayı metaveride yok, yıl sonu varsayılır)", "kişi", "SGK 2025 Yıllığı, Tablo 1.10 (2016–2025)", "sgk_maruziyet"),
    V("sigortali_t111", "Aynı, o yılın yıllığı Tablo 1.11 toplamı (2016: stajyer/kursiyer dahil, +359.345; 2018: Bingöl/Bitlis ±2)", "kişi", "SGK Yıllık, Tablo 1.11", "sgk_maruziyet"),
    V("isyeri", "4/1-a işyeri sayısı", "adet", "SGK Yıllık, Tablo 1.11", "sgk_maruziyet"),
    V("insaat_sigortali", "İnşaat (NACE 41+42+43) zorunlu sigortalı sayısı (2016: stajyer dahil, revize yok; 2025: Rev.2.1)", "kişi", "SGK Yıllık, Tablo 1.11", "sgk_maruziyet"),
    V("insaat_isyeri", "İnşaat (NACE 41+42+43) işyeri sayısı", "adet", "SGK Yıllık, Tablo 1.11", "sgk_maruziyet"),
    # türetilmiş oranlar
    V("kaza_100k", "İş kazası hızı: kaza / sigortali × 100.000", "100 bin sigortalı başına", "türetilmiş", "oran"),
    V("kaza_g5p_100k", "Ciddi (5+ gün) iş kazası hızı — BİRİNCİL SONUÇ (2018'de NA: siddet_kirilim)", "100 bin sigortalı başına", "türetilmiş", "oran"),
    V("olum_100k", "Ölümlü iş kazası hızı: olum / sigortali × 100.000", "100 bin sigortalı başına", "türetilmiş", "oran"),
    V("sig_ik_100k", "Sürekli iş göremezlik geliri bağlanma hızı", "100 bin sigortalı başına", "türetilmiş", "oran"),
    V("gig_gun_kaza", "Kaza başına ortalama geçici iş göremezlik günü (2018'de NA)", "gün/kaza", "türetilmiş", "oran"),
    V("olum_kaza_1000", "Ölüm / kaza × 1000 (ağırlık ve eksik bildirim göstergesi)", "‰", "türetilmiş", "oran"),
    V("insaat_payi", "İnşaat sigortalısının toplam sigortalı içindeki payı", "oran (0–1)", "türetilmiş", "oran"),
    V("kaza_100k_nufus", "İş kazası / nüfus × 100.000 (alternatif payda)", "100 bin kişi başına", "türetilmiş", "oran"),
    V("olum_100k_nufus", "İş kazası ölümü / nüfus × 100.000 (alternatif payda)", "100 bin kişi başına", "türetilmiş", "oran"),
    V("sigortali_nufus", "Sigortalı / nüfus (kayıtlı istihdam yoğunluğu)", "oran (0–1)", "türetilmiş", "oran"),
    # dış veriler
    V("nufus", "Yıl sonu (31 Aralık) nüfus", "kişi", "Eurostat demo_r_pjanaggr3 (1 Ocak t+1); 2025: TÜİK ADNKS", "dis"),
    V("gsyh_milyon_tl", "GSYH, cari fiyatlarla", "milyon TL", "Eurostat nama_10r_3gdp (MIO_NAC)", "dis"),
    V("gsyh_kisi_pps", "Kişi başı GSYH, satın alma gücü standardı", "PPS (EU27_2020)", "Eurostat nama_10r_3gdp (PPS_EU27_2020_HAB)", "dis"),
    V("ruhsat_daire", "Yapı ruhsatı verilen daire sayısı", "daire", "TÜİK Yapı İzin İstatistikleri", "dis"),
    V("iskan_daire", "Yapı kullanma izin belgesi verilen daire sayısı", "daire", "TÜİK Yapı İzin İstatistikleri", "dis"),
    V("ruhsat_daire_1000", "Ruhsatlı daire / nüfus × 1000", "1000 kişi başına", "türetilmiş", "dis"),
    V("aldigi_goc", "İlin aldığı iç göç (2022–2025)", "kişi", "TÜİK İç Göç İstatistikleri", "dis"),
    V("verdigi_goc", "İlin verdiği iç göç (2022–2025)", "kişi", "TÜİK İç Göç İstatistikleri", "dis"),
    V("net_goc_hizi", "Net göç hızı (2022–2025)", "‰", "TÜİK İç Göç İstatistikleri", "dis"),
    # deprem yoğunluğu (zamanla sabit, kesitsel; her yıl satırında tekrarlanır — yıllar boyunca TOPLANMAZ)
    # hasar: deprem11 dışı 0. kura: deprem11 + 4 komşu (Bingöl 89, Kayseri 288, Sivas 164, Tunceli 298), diğerleri 0
    V("hasar_konut_agir", "Acil yıkılacak + ağır hasarlı + yıkık konut (6 Mart 2023)", "konut", "SBB 2023 raporu, Tablo 20 (ÇŞİDB)", "deprem"),
    V("hasar_konut_orta_ustu_2026", "Orta ve üstü hasarlı konut (26 Ocak 2026)", "konut", "SBB 2026 raporu, Tablo 7 (ÇŞİDB)", "deprem"),
    V("kura_konut", "Kurası çekilen afet konutu (26 Ocak 2026, kümülatif)", "konut", "SBB 2026 raporu, Tablo 10 (AFAD, ÇŞİDB)", "deprem"),
    V("hasar_agir_1000", "Ağır hasarlı konut / 2022 yıl sonu nüfusu × 1000", "1000 kişi başına", "türetilmiş", "deprem"),
    V("kura_konut_1000", "Kurası çekilen afet konutu / 2022 yıl sonu nüfusu × 1000 (yeniden yapım dozu)", "1000 kişi başına", "türetilmiş", "deprem"),
]
COLUMNS = [v.ad for v in VARIABLES]


def _safe_div(a, b, k=1.0):
    a, b = np.asarray(a, float), np.asarray(b, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.where(b > 0, a / b * k, np.nan)
    return r


INT_COLS = ["nufus", "ruhsat_daire", "aldigi_goc", "verdigi_goc", "hasar_konut_agir",
            "hasar_konut_orta_ustu_2026", "kura_konut"]


def build_panel(log: ParseLog | None = None) -> tuple[pd.DataFrame, ParseLog]:
    log = log or ParseLog()
    sgk, log = parse_all(log=log)
    il = load_iller()
    df = sgk.merge(il[["plaka", "il", "nuts3", "deprem11", "ohal10", "komsu1"]], on="plaka", how="left",
                   validate="many_to_one")

    es = load_eurostat(log)
    goc = load_ic_goc(log)
    df = df.merge(es[["plaka", "yil", "nufus_yilsonu_es", "gsyh_milyon_tl", "gsyh_kisi_pps"]],
                  on=["plaka", "yil"], how="left", validate="one_to_one")
    df = df.merge(goc, on=["plaka", "yil"], how="left", validate="one_to_one")
    # Nüfus: Eurostat (kaydırılmış) öncelikli; yoksa TÜİK. Örtüşen yıllarda iki kaynak karşılaştırılır.
    both = df.dropna(subset=["nufus_yilsonu_es", "nufus_yilsonu_tuik"])
    diff = (both.nufus_yilsonu_es - both.nufus_yilsonu_tuik).abs()
    log.add(0, "Nüfus", "Eurostat(1 Ocak t+1) = TÜİK ADNKS(31 Aralık t), örtüşen il-yıllar",
            len(both) >= 3 * 81 and bool((diff < 0.5).all()),
            f"{len(both)} il-yıl; maks fark={diff.max():.0f}")
    df["nufus"] = df.nufus_yilsonu_es.fillna(df.nufus_yilsonu_tuik)

    df = df.merge(load_yapi_izni(log), on=["plaka", "yil"], how="left", validate="one_to_one")

    h = load_hasar(log)
    n22 = df.loc[df.yil == 2022, ["plaka", "nufus"]].rename(columns={"nufus": "n22"})
    h = h.merge(n22, on="plaka", how="left")
    h = h.assign(hasar_konut_agir=h.konut_acil_agir_yikik_2023, hasar_konut_orta_ustu_2026=h.konut_orta_ustu_2026,
                 kura_konut=h.kura_konut_2026,
                 hasar_agir_1000=_safe_div(h.konut_acil_agir_yikik_2023, h.n22, 1000),
                 kura_konut_1000=_safe_div(h.kura_konut_2026, h.n22, 1000))
    hcols = ["hasar_konut_agir", "hasar_konut_orta_ustu_2026", "kura_konut", "hasar_agir_1000", "kura_konut_1000"]
    df = df.merge(h[["plaka"] + hcols], on="plaka", how="left", validate="many_to_one")
    # deprem11 dışı iller tanım gereği 0; deprem11 ilinde eksik doz 0'a çevrilmez, hata verir.
    out = df.deprem11 == 0
    df.loc[out, hcols] = df.loc[out, hcols].fillna(0.0)
    if df.loc[~out, hcols].isna().any().any() or not (df.loc[~out, "kura_konut"] > 0).all():
        raise ValueError("deprem11 ilinde eksik veya sıfır doz değişkeni")

    # tedavi göstergeleri
    df["sonrasi"] = (df.yil >= DEPREM_YILI).astype(int)
    df["tedavi"] = df.deprem11 * df.sonrasi
    df["kismi_tedavi"] = ((df.yil == DEPREM_YILI) & (df.deprem11 == 1)).astype(int)
    df["siddet_kirilim"] = (df.yil == SIDDET_KIRILIM_YILI).astype(int)
    df["nace_rev_b1"] = np.where(df.yil >= 2025, 2.1, 2.0)

    # oranlar
    df["kaza_100k"] = _safe_div(df.kaza, df.sigortali, 1e5)
    df["kaza_g5p_100k"] = np.where(df.siddet_kirilim == 1, np.nan, _safe_div(df.kaza_g5p, df.sigortali, 1e5))
    df["olum_100k"] = _safe_div(df.olum, df.sigortali, 1e5)
    df["sig_ik_100k"] = _safe_div(df.sig_ik, df.sigortali, 1e5)
    df["gig_gun_kaza"] = np.where(df.siddet_kirilim == 1, np.nan, _safe_div(df.gig_gun, df.kaza))
    df["olum_kaza_1000"] = _safe_div(df.olum, df.kaza, 1000)
    df["insaat_payi"] = _safe_div(df.insaat_sigortali, df.sigortali)
    df["kaza_100k_nufus"] = _safe_div(df.kaza, df.nufus, 1e5)
    df["olum_100k_nufus"] = _safe_div(df.olum, df.nufus, 1e5)
    df["sigortali_nufus"] = _safe_div(df.sigortali, df.nufus)
    df["ruhsat_daire_1000"] = _safe_div(df.ruhsat_daire, df.nufus, 1000)

    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise KeyError(f"Sözlükte olup panelde olmayan sütunlar: {missing}")
    df = df[COLUMNS].sort_values(["plaka", "yil"]).reset_index(drop=True)
    # Sayım niteliğindeki dış değişkenler tamsayı (eksikler için Int64) — CSV'de yuvarlama/bilimsel
    # gösterim oluşmaz. Tamsayı olmayan değer gelirse sessizce kırpılmaz, hata verir.
    for c in INT_COLS:
        v = df[c].dropna()
        if not (v == v.round()).all():
            raise ValueError(f"{c}: tamsayı olmayan değer")
        df[c] = df[c].round().astype("Int64")
    return df, log


def data_dictionary_md(df: pd.DataFrame) -> str:
    """docs/veri_sozlugu.md içeriği — VARIABLES + gözlenen kapsam."""
    lines = ["# Veri sözlüğü — `data/processed/panel_il_yil.csv`", "",
             "Bu dosya `scripts/build_panel.py` tarafından otomatik üretilir; elle düzenlemeyin.", "",
             f"Birim: il × yıl. Satır: {len(df)} ({df.plaka.nunique()} il × {df.yil.nunique()} yıl, "
             f"{df.yil.min()}–{df.yil.max()}). Birincil anahtar: (plaka, yil).", ""]
    grup_ad = {"kimlik": "Kimlik", "tedavi": "Tedavi göstergeleri", "sgk_sayim": "SGK sayımları (sonuç değişkenleri)",
               "sgk_maruziyet": "SGK maruziyet (paydalar)", "oran": "Türetilmiş oranlar", "dis": "Dış veriler",
               "deprem": "Deprem yoğunluğu (yalnız OHAL illeri; diğerleri 0)"}
    for g, baslik in grup_ad.items():
        lines += [f"## {baslik}", "", "| Değişken | Tanım | Birim | Kaynak | Dolu yıllar | Eksik |", "|---|---|---|---|---|---|"]
        for v in [v for v in VARIABLES if v.grup == g]:
            s = df[v.ad]
            yrs = sorted(df.loc[s.notna(), "yil"].unique())
            cov = f"{yrs[0]}–{yrs[-1]}" if yrs else "—"
            lines.append(f"| `{v.ad}` | {v.tanim} | {v.birim} | {v.kaynak} | {cov} | {int(s.isna().sum())} |")
        lines.append("")
    return "\n".join(lines)
