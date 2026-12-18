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


class DataQualityError(RuntimeError):
    pass


def run_checks(df: pd.DataFrame, log: ParseLog) -> dict:
    res: list[dict] = []

    def add(sinif, kontrol, ok, detay=""):
        res.append({"sinif": sinif, "kontrol": kontrol, "sonuc": "GEÇTİ" if ok else "KALDI", "detay": detay})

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
    add("ZORUNLU", "OHAL ili sayısı = 11", df.loc[df.ohal == 1, "plaka"].nunique() == 11)
    add("ZORUNLU", "ayrıştırma kontrollerinin tamamı geçti", (log.frame().sonuc == "GEÇTİ").all(),
        f"{(log.frame().sonuc == 'KALDI').sum()} başarısız")
    for c, yrs in (("nufus", range(2016, 2026)), ("ruhsat_daire", range(2016, 2026)),
                   ("gsyh_kisi_pps", range(2016, 2025)), ("net_goc_hizi", range(2022, 2026))):
        sub = df[df.yil.isin(list(yrs))][c]
        add("ZORUNLU", f"{c} beklenen yıllarda ({min(yrs)}–{max(yrs)}) tam", int(sub.isna().sum()) == 0,
            f"eksik={int(sub.isna().sum())}")

    # --- UYARI: il düzeyinde yıl-yıl sıçramalar (taban ≥ 50 gözlem, oran ≥ 2 kat veya ≤ yarı)
    outl = []
    for col, base in (("kaza", 50), ("sigortali", 1000), ("olum", 10)):
        d = df.sort_values(["plaka", "yil"]).copy()
        d["prev"] = d.groupby("plaka")[col].shift()
        d = d[(d.prev >= base) & d[col].notna()]
        d["kat"] = d[col] / d.prev
        flag = d[(d.kat >= 2) | (d.kat <= 0.5)]
        for _, r in flag.iterrows():
            outl.append({"degisken": col, "il": r.il, "plaka": r.plaka, "yil": int(r.yil),
                         "onceki": int(r.prev), "deger": int(r[col]), "kat": round(float(r.kat), 2), "ohal": int(r.ohal)})
    outl = pd.DataFrame(outl)
    add("UYARI", "il düzeyi yıl-yıl ≥2× / ≤½ sıçramalar (insan incelemesi)", True, f"{len(outl)} işaret")

    # --- BİLGİ
    nat = df.groupby("yil")[["kaza", "kaza_g5p", "olum", "sig_ik", "gig_gun", "sigortali", "insaat_sigortali", "nufus"]].sum()
    nat["kaza_100k"] = nat.kaza / nat.sigortali * 1e5
    nat["olum_100k"] = nat.olum / nat.sigortali * 1e5
    nat["insaat_payi_%"] = nat.insaat_sigortali / nat.sigortali * 100
    grp = df.assign(grup=np.where(df.ohal == 1, "OHAL (11)", "Diğer (70)")).groupby(["grup", "yil"])[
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
    plain = {"yil", "plaka", "ohal"}  # kimlik sütunları binlik ayraçsız
    out = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    out += ["| " + " | ".join(str(v) if c in plain else f(v) for c, v in zip(cols, row)) + " |"
            for row in df.itertuples(index=False)]
    return "\n".join(out)


def report_md(df: pd.DataFrame, log: ParseLog, chk: dict, meta: dict) -> str:
    L = ["# Veri kalite raporu — il × yıl paneli", "",
         f"Üretim: {meta['zaman']} · Kod sürümü: {meta['surum']} · git: `{meta['git']}`", "",
         f"Çıktı: `data/processed/panel_il_yil.csv` — {len(df)} satır × {df.shape[1]} sütun. "
         f"SHA-256: `{meta['sha256'][:16]}…`", "",
         "## 1. Özet", ""]
    s = chk["sonuclar"]
    pf = log.frame()
    L += [f"- Ayrıştırma kontrolleri: **{(pf.sonuc == 'GEÇTİ').sum()} / {len(pf)} geçti**",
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
    L += ["## 5. OHAL illeri vs diğer iller", "", _md_table(chk["grup"].reset_index()), ""]
    L += ["## 6. Aykırı yıl-yıl sıçramalar (≥2× veya ≤½; taban: kaza≥50, sigortalı≥1000, ölüm≥10)", "",
          _md_table(chk["aykiri"]) if len(chk["aykiri"]) else "_Yok._", ""]
    L += ["## 7. Ayrıştırma kontrol kaydının tamamı", "", "<details><summary>Aç</summary>", "",
          _md_table(pf), "", "</details>", ""]
    return "\n".join(L)
