"""Panel düzeyi veri kalite kontrolleri ve Markdown rapor üretimi.

Kontroller üç sınıftır:
  ZORUNLU  : başarısızsa hat durur (anahtar bütünlüğü, kapsam, mantıksal sınırlar).
  UYARI    : rapora yazılır, insan incelemesi gerekir (aykırı yıl-yıl sıçramalar vb.).
  BİLGİ    : betimsel tablolar (ulusal seriler, OHAL vs diğer).
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from .panel import COLUMNS, VARIABLES
from .sgk import ParseLog

SGK_CORE = [v.ad for v in VARIABLES if v.grup in ("sgk_sayim", "sgk_maruziyet")]


OUTLIER_BASES = {"kaza": 50, "kaza_g5p": 30, "olum": 10, "gig_gun": 5000, "sig_ik": 30,
                 "sigortali": 1000, "insaat_sigortali": 500, "nufus": 10000, "ruhsat_daire": 2000}


class DataQualityError(RuntimeError):
    pass


def run_checks(df: pd.DataFrame, log: ParseLog) -> dict:
    res: list[dict] = []

    def add(sinif, kontrol, ok, detay="", sonuc=None):
        res.append({"sinif": sinif, "kontrol": kontrol, "sonuc": sonuc or ("GEÇTİ" if ok else "KALDI"), "detay": detay})

    # --- ZORUNLU
    add("ZORUNLU", "birincil anahtar (plaka, yil) benzersiz", not df.duplicated(["plaka", "yil"]).any())
    add("ZORUNLU", "dengeli panel: 81 il × 10 yıl", len(df) == 810 and df.groupby("yil").plaka.nunique().eq(81).all(),
        f"{len(df)} satır")
    add("ZORUNLU", "sütunlar = veri sözlüğü", list(df.columns) == COLUMNS)
    na = df[SGK_CORE].isna().sum()
    add("ZORUNLU", "SGK sayım/maruziyet değişkenlerinde eksik yok", int(na.sum()) == 0, na[na > 0].to_dict().__str__())
    neg = (df.select_dtypes("number") < 0).sum()
    neg = neg.drop(labels=[c for c in ("net_goc_hizi",) if c in neg.index])
    add("ZORUNLU", "negatif değer yok (net göç hızı hariç)", int(neg.sum()) == 0, neg[neg > 0].to_dict().__str__())
    add("ZORUNLU", "kaza ≥ 5+ gün kazası; kaza = E + K", bool((df.kaza >= df.kaza_g5p).all() and (df.kaza == df.kaza_e + df.kaza_k).all()))
    parts = df[["kaza_calisir", "kaza_gun0", "kaza_g2", "kaza_g3", "kaza_g4", "kaza_g5p"]].sum(axis=1)
    add("ZORUNLU", "kaza = iş göremezlik süresi kırılımlarının toplamı", bool((parts == df.kaza).all()))
    add("ZORUNLU", "insaat_sigortali ≤ sigortali", bool((df.insaat_sigortali <= df.sigortali).all()))
    add("ZORUNLU", "0 < sigortali/nufus < 1", bool(df.sigortali_nufus.between(0, 1, inclusive="neither").all()),
        f"aralık {df.sigortali_nufus.min():.3f}–{df.sigortali_nufus.max():.3f}")
    add("ZORUNLU", "deprem11 = 11 il; ohal10 = 10 il ⊂ deprem11 (Elazığ hariç); komsu1 = 10 il, tedavi dışı",
        df.loc[df.deprem11 == 1, "plaka"].nunique() == 11 and df.loc[df.ohal10 == 1, "plaka"].nunique() == 10
        and bool((df.deprem11 >= df.ohal10).all()) and df.loc[df.komsu1 == 1, "plaka"].nunique() == 10
        and not ((df.komsu1 == 1) & (df.deprem11 == 1)).any())
    pk = log.frame()
    pk = pk[pk.sinif == "KONTROL"]
    add("ZORUNLU", "ayrıştırma kontrollerinin tamamı geçti", bool((pk.sonuc == "GEÇTİ").all()),
        f"{len(pk)} kontrol, {(pk.sonuc == 'KALDI').sum()} başarısız")
    add("ZORUNLU", "deprem11 illerinde doz değişkenleri pozitif",
        bool((df.loc[df.deprem11 == 1, ["kura_konut", "hasar_konut_agir"]] > 0).all().all()))
    add("ZORUNLU", "Σ kura_konut (2023 kesiti) = SBB toplamı 433.667",
        int(df.loc[df.yil == 2023, "kura_konut"].sum()) == 433667)
    add("ZORUNLU", "2018 şiddet kırılımı işaretli; birincil oran 2018'de NA",
        bool(df.loc[df.yil == 2018, "siddet_kirilim"].eq(1).all() and df.loc[df.yil == 2018, "kaza_g5p_100k"].isna().all()
             and df.loc[df.yil != 2018, "kaza_g5p_100k"].notna().all()))
    for c, yrs in (("nufus", range(2016, 2026)), ("ruhsat_daire", range(2016, 2026)),
                   ("gsyh_kisi_pps", range(2016, 2025)), ("net_goc_hizi", range(2022, 2026))):
        sub = df[df.yil.isin(list(yrs))][c]
        add("ZORUNLU", f"{c} beklenen yıllarda ({min(yrs)}–{max(yrs)}) tam", int(sub.isna().sum()) == 0,
            f"eksik={int(sub.isna().sum())}")

    # --- UYARI: il düzeyinde yıl-yıl sıçramalar. Kural simetrik: max(önceki, şimdiki) ≥ taban ve
    # oran ≥ 2 veya ≤ ½. z = (şimdiki − önceki)/√(şimdiki + önceki): eşit Poisson hızı altında
    # yaklaşık standart normal; küçük sayımlarda (ölüm) sıçramanın gürültüden ayrılmasına yardım eder.
    outl = []
    for col, base in OUTLIER_BASES.items():
        d = df.sort_values(["plaka", "yil"]).copy()
        d["prev"] = d.groupby("plaka")[col].shift()
        d = d[d.prev.notna() & d[col].notna()]
        d = d[np.maximum(d.prev, d[col]) >= base]
        kat = d[col] / d.prev.where(d.prev > 0)
        d = d.assign(kat=kat, z=(d[col] - d.prev) / np.sqrt((d[col] + d.prev).astype(float)))
        flag = d[(d[col] == 0) | (d.prev == 0) | (d.kat >= 2) | (d.kat <= 0.5)]
        for _, r in flag.iterrows():
            outl.append({"degisken": col, "il": r.il, "plaka": int(r.plaka), "yil": int(r.yil),
                         "onceki": int(r.prev), "deger": int(r[col]),
                         "kat": round(float(r.kat), 2) if pd.notna(r.kat) else np.nan,
                         "z": round(float(r.z), 1), "deprem11": int(r.deprem11)})
    outl = pd.DataFrame(outl)
    if len(outl):
        outl = outl.sort_values(["degisken", "deprem11", "z"], ascending=[True, False, False],
                                key=lambda s: s.abs() if s.name == "z" else s).reset_index(drop=True)
    add("UYARI", "il düzeyi yıl-yıl ≥2× / ≤½ sıçramalar (insan incelemesi)", True,
        f"{len(outl)} işaret; " + ", ".join(f"{k}≥{v}" for k, v in OUTLIER_BASES.items()),
        sonuc="İŞARET" if len(outl) else "GEÇTİ")

    # --- BİLGİ
    nat = df.groupby("yil")[["kaza", "kaza_g5p", "olum", "sig_ik", "gig_gun", "sigortali", "insaat_sigortali", "nufus"]].sum()
    nat["kaza_100k"] = nat.kaza / nat.sigortali * 1e5
    nat["olum_100k"] = nat.olum / nat.sigortali * 1e5
    nat["insaat_payi_%"] = nat.insaat_sigortali / nat.sigortali * 100
    nat["g5p_payi_%"] = nat.kaza_g5p / nat.kaza * 100      # 2018 kırılımı burada görünür
    grp = df.assign(grup=np.select([df.deprem11 == 1, df.komsu1 == 1], ["Deprem bölgesi", "Komşu-10"], "Donör-60"))
    grp = grp.groupby(["grup", "yil"])[
        ["kaza", "olum", "kaza_g5p", "sigortali", "insaat_sigortali"]].sum()
    grp["kaza_100k"] = grp.kaza / grp.sigortali * 1e5
    grp["olum_100k"] = grp.olum / grp.sigortali * 1e5
    grp["g5p_100k"] = grp.kaza_g5p / grp.sigortali * 1e5
    grp["insaat_payi_%"] = grp.insaat_sigortali / grp.sigortali * 100

    res_df = pd.DataFrame(res)
    failed = res_df[(res_df.sinif == "ZORUNLU") & (res_df.sonuc == "KALDI")]
    return {"sonuclar": res_df, "aykiri": outl, "ulusal": nat, "grup": grp, "failed": failed}


def _md_table(df: pd.DataFrame, floatfmt: str = "{:,.1f}") -> str:
    def f(x):
        if isinstance(x, (float, np.floating)):
            return "" if np.isnan(x) else floatfmt.format(x)
        if isinstance(x, (int, np.integer)):
            return f"{x:,}"
        return str(x)
    cols = list(df.columns)
    plain = {"yil", "plaka", "deprem11"}  # kimlik sütunları binlik ayraçsız
    out = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    out += ["| " + " | ".join(str(v) if c in plain else f(v) for c, v in zip(cols, row)) + " |"
            for row in df.itertuples(index=False)]
    return "\n".join(out)


def report_md(df: pd.DataFrame, log: ParseLog, chk: dict, meta: dict) -> str:
    L = ["# Veri kalite raporu — il × yıl paneli", "",
         f"Üretim: {meta['zaman']} · Kod sürümü: {meta['surum']} · git: `{meta['git']}`", "",
         f"Çıktı: `data/processed/panel_il_yil.csv` — {len(df)} satır × {df.shape[1]} sütun. "
         f"SHA-256 (LF baytları): `{meta['sha256']}`", "",
         f"Kod özeti (src/ + scripts/ .py, SHA-256): `{meta.get('kod_sha256', '?')}`", "",
         "## 1. Özet", ""]
    s = chk["sonuclar"]
    pf = log.frame()
    pk = pf[pf.sinif == "KONTROL"]
    L += [f"- Ayrıştırma kontrolleri: **{(pk.sonuc == 'GEÇTİ').sum()} / {len(pk)} geçti** "
          f"(ayrıca {len(pf) - len(pk)} bilgi kaydı: ile atanmamış hacim, dipnotlar, sınıflama etiketleri)",
          f"- Panel kontrolleri (ZORUNLU): **{((s.sinif == 'ZORUNLU') & (s.sonuc == 'GEÇTİ')).sum()} / {(s.sinif == 'ZORUNLU').sum()} geçti**",
          f"- İnsan incelemesi gereken aykırı sıçrama: **{len(chk['aykiri'])}**", ""]
    L += ["## 2. Panel kontrolleri", "", _md_table(s), ""]
    L += ["## 3. İle atanmamış hacim (SGK Toplam satırına dahil, il panelinde yok)", "",
          "SGK il tablolarında 'Bilinmeyen' il ve 'Sigortalılığı sona erdikten sonra meslek hastalığı teşhisi konulan' "
          "satırları ile atanamaz. İş kazası ve ölümde ihmal edilebilir; meslek hastalığında büyüktür → `mh` il "
          "karşılaştırmalarında temkinli kullanılmalı.", ""]
    ua = pf[pf.kontrol.str.startswith("ile atanmamış hacim")]
    L += [_md_table(ua[["yil", "tablo", "kontrol", "detay"]]) if len(ua) else "_Yok._", ""]
    L += ["## 4. Ulusal seriler (Σ 81 il)", "", _md_table(chk["ulusal"].reset_index()), ""]
    L += ["## 5. Gruplar: Deprem bölgesi (tedavi), Komşu-10 (birinci halka), Donör-60", "", _md_table(chk["grup"].reset_index()), ""]
    L += ["## 6. Aykırı yıl-yıl sıçramalar (≥2× veya ≤½; max(önceki, şimdiki) ≥ taban)", "",
          "Tabanlar: " + ", ".join(f"`{k}` ≥ {v}" for k, v in OUTLIER_BASES.items()) +
          ". Sıra: değişken, OHAL önce, |z| büyükten küçüğe. |z| < 2 olan ölüm sıçramaları büyük olasılıkla "
          "Poisson gürültüsüdür.", "",
          _md_table(chk["aykiri"]) if len(chk["aykiri"]) else "_Yok._", ""]
    nace = pf[pf.kontrol.str.startswith("NACE")]
    L += ["## 7. Sınıflama izleme (Tablo 1.11 inşaat satırları)", "",
          "2025 tablosu NACE Rev.2.1'e geçmiştir; 41. bölümün adı değişmiştir. `insaat_*` değişkenlerinde "
          "2024→2025 tanım kırılması olabilir (resmî eşleme tablosuyla doğrulanmalı).", "",
          _md_table(nace[["yil", "kontrol", "detay"]]) if len(nace) else "_Yok._", ""]
    L += ["## 8. Ayrıştırma kontrol kaydının tamamı", "", "<details><summary>Aç</summary>", "",
          _md_table(pf), "", "</details>", ""]
    return "\n".join(L)
