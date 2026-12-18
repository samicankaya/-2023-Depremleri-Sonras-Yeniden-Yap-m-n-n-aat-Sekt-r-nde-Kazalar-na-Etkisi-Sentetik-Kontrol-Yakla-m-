"""Dış veri yükleyicileri — hepsi doğrudan ham dosyalardan (data/raw/external) okur.

Her fonksiyon (plaka, yil) anahtarlı uzun tablo döndürür ve kendi bütünlük kontrollerini
`ParseLog`a yazar. Kaynak ve tanım notları: data/raw/external/*/KAYNAK.md
"""

from __future__ import annotations

import json

import pandas as pd

from .iller import load_iller, require_plaka
from .paths import RAW_EXTERNAL
from .sgk import ParseLog


# --------------------------------------------------------------------------- Eurostat
def _eurostat_tr_nuts3(fname: str) -> pd.DataFrame:
    """Eurostat JSON-stat 2.0 -> (nuts3, yil, deger), yalnız TR NUTS3."""
    d = json.loads((RAW_EXTERNAL / "eurostat" / fname).read_text(encoding="utf-8"))
    ids, size = d["id"], d["size"]
    for dim in ids:
        if dim not in ("geo", "time") and len(d["dimension"][dim]["category"]["index"]) != 1:
            raise ValueError(f"{fname}: '{dim}' boyutu tek değerli değil — filtre eksik")
    stride = [1] * len(size)
    for k in range(len(size) - 2, -1, -1):
        stride[k] = stride[k + 1] * size[k + 1]
    gi, ti = ids.index("geo"), ids.index("time")
    inv_g = {v: k for k, v in d["dimension"]["geo"]["category"]["index"].items()}
    inv_t = {v: k for k, v in d["dimension"]["time"]["category"]["index"].items()}
    rows = []
    for key, val in d["value"].items():
        k = int(key)
        g = inv_g[(k // stride[gi]) % size[gi]]
        if g.startswith("TR") and len(g) == 5:
            rows.append((g, int(inv_t[(k // stride[ti]) % size[ti]]), float(val)))
    return pd.DataFrame(rows, columns=["nuts3", "yil", "deger"])


def _nuts3_to_plaka(df: pd.DataFrame) -> pd.DataFrame:
    m = load_iller()[["plaka", "nuts3"]]
    out = df.merge(m, on="nuts3", how="left", validate="many_to_one")
    if out.plaka.isna().any():
        raise ValueError(f"Eşleşmeyen NUTS3: {out[out.plaka.isna()].nuts3.unique()}")
    return out.drop(columns="nuts3")


def load_eurostat(log: ParseLog) -> pd.DataFrame:
    """Nüfus (yıl sonu, Eurostat 1 Ocak t+1) ve GSYH (cari TL, kişi başı PPS)."""
    pop = _nuts3_to_plaka(_eurostat_tr_nuts3("demo_r_pjanaggr3.json")).rename(columns={"deger": "nufus_1ocak"})
    # Yıl sonu nüfusu: 31 Aralık t = 1 Ocak (t+1)
    ys = pop.assign(yil=pop.yil - 1).rename(columns={"nufus_1ocak": "nufus_yilsonu_es"})
    gdp = _nuts3_to_plaka(_eurostat_tr_nuts3("nama_10r_3gdp_MIO_NAC.json")).rename(columns={"deger": "gsyh_milyon_tl"})
    pps = _nuts3_to_plaka(_eurostat_tr_nuts3("nama_10r_3gdp_PPS_HAB.json")).rename(columns={"deger": "gsyh_kisi_pps"})
    out = pop.merge(ys, on=["plaka", "yil"], how="outer").merge(gdp, on=["plaka", "yil"], how="outer") \
             .merge(pps, on=["plaka", "yil"], how="outer")
    for col in ("nufus_1ocak", "gsyh_milyon_tl", "gsyh_kisi_pps"):
        cov = out.dropna(subset=[col]).groupby("yil").plaka.nunique()
        full = sorted(cov[cov == 81].index)
        log.add(0, "Eurostat", f"kapsam [{col}]", bool(full), f"81 il tam yıllar: {full[0]}–{full[-1]}" if full else "yok")
    return out


# --------------------------------------------------------------------------- TÜİK
def load_yapi_izni(log: ParseLog) -> pd.DataFrame:
    """İl × yıl yapı ruhsatı ve yapı kullanma izni (daire sayısı), yıllık satırlar."""
    v = pd.read_excel(RAW_EXTERNAL / "tuik" / "yapi_izni_il_daire_2010_2026.xls", header=None)
    hdr = next(i for i in range(10) if str(v.iloc[i, 4]).strip() == "Adana")
    iller = [require_plaka(x) for x in v.iloc[hdr, 4:85]]
    if len(set(iller)) != 81:
        raise ValueError("Yapı izni: 81 il sütunu yok")
    blocks = {}
    for i in range(hdr + 1, len(v)):
        lbl = v.iloc[i, 0]
        if isinstance(lbl, str) and lbl.strip() in ("Yapı ruhsatı", "Yapı kullanma izin belgesi"):
            blocks[lbl.strip()] = i
    if set(blocks) != {"Yapı ruhsatı", "Yapı kullanma izin belgesi"}:
        raise ValueError(f"Yapı izni blokları: {blocks}")
    starts = sorted(blocks.values()) + [len(v)]
    rows = []
    for name, col in (("Yapı ruhsatı", "ruhsat_daire"), ("Yapı kullanma izin belgesi", "iskan_daire")):
        a = blocks[name]
        b = starts[starts.index(a) + 1]
        for i in range(a, b):
            y, q = v.iloc[i, 1], v.iloc[i, 2]
            if pd.notna(y) and pd.isna(q):          # yıllık satır (çeyrek boş)
                vals = pd.to_numeric(v.iloc[i, 4:85], errors="raise").astype(float)
                tot = float(v.iloc[i, 3])
                ok = abs(vals.sum() - tot) < 0.5
                log.add(int(y), "TÜİK yapı izni", f"Σ il = Toplam [{col}]", ok, f"Σil={vals.sum():.0f} toplam={tot:.0f}")
                rows += [(p, int(y), col, val) for p, val in zip(iller, vals)]
    df = pd.DataFrame(rows, columns=["plaka", "yil", "degisken", "deger"])
    # pivot (pivot_table değil): aynı il-yıl iki kez gelirse sessizce ortalamak yerine hata verir
    return df.pivot(index=["plaka", "yil"], columns="degisken", values="deger").reset_index()


def load_ic_goc(log: ParseLog) -> pd.DataFrame:
    """İl × yıl iç göç (2022–2025). Nüfus = ADNKS yıl sonu."""
    out = []
    for f in sorted((RAW_EXTERNAL / "tuik").glob("ic_goc_*.xls")):
        yil = int(f.stem.split("_")[-1])
        v = pd.read_excel(f, header=None)
        src = " ".join(str(x) for x in v[0] if isinstance(x, str) and "TÜİK" in x)
        log.add(yil, "TÜİK iç göç", "dosya yılı = dipnot yılı", str(yil) in src, src[:60])
        rows = v[v[0].map(lambda x: isinstance(x, str))].copy()
        top = rows[rows[0].str.contains("Toplam", na=False)].iloc[0]
        recs = []
        for _, r in rows.iterrows():
            try:
                p = require_plaka(r[0])
            except KeyError:
                continue
            recs.append({"plaka": p, "yil": yil, "nufus_yilsonu_tuik": float(r[1]), "aldigi_goc": float(r[2]),
                         "verdigi_goc": float(r[3]), "net_goc": float(r[4]), "net_goc_hizi": float(r[5])})
        g = pd.DataFrame(recs)
        if len(g) != 81 or g.plaka.nunique() != 81:
            raise ValueError(f"İç göç {yil}: {len(g)} il")
        for col, j in (("nufus_yilsonu_tuik", 1), ("aldigi_goc", 2), ("verdigi_goc", 3), ("net_goc", 4)):
            log.add(yil, "TÜİK iç göç", f"Σ il = Toplam [{col}]", abs(g[col].sum() - float(top[j])) < 0.5,
                    f"Σil={g[col].sum():.0f} toplam={float(top[j]):.0f}")
        bad = g[(g.aldigi_goc - g.verdigi_goc - g.net_goc).abs() > 0.5]
        log.add(yil, "TÜİK iç göç", "aldığı − verdiği = net", bad.empty, f"tutarsız: {bad.plaka.tolist()}" if len(bad) else "")
        out.append(g)
    return pd.concat(out, ignore_index=True)


# --------------------------------------------------------------------------- SBB (11 il, kesitsel)
def load_hasar(log: ParseLog) -> pd.DataFrame:
    """Deprem hasarı ve yeniden yapım (kesitsel; elle aktarılmış SBB tabloları).

    Hasar sütunları 11 il (deprem11); kura sütunları 11 il + kura çekilen 4 komşu il (Bingöl, Kayseri,
    Sivas, Tunceli). Bölge toplamları rapordaki 'Toplam' satırlarıyla karşılaştırılır.
    """
    df = pd.read_csv(RAW_EXTERNAL / "sbb" / "deprem_il_hasar.csv")
    df["plaka_chk"] = df["il"].map(require_plaka)
    if (df.plaka_chk != df.il_kodu).any():
        raise ValueError("Hasar tablosunda il kodu / ad uyuşmazlığı")
    expected = {"konut_acil_agir_yikik_2023": 518009, "konut_orta_2023": 131577, "konut_az_2023": 1279727,
                "toplam_bina_2023": 2618697, "konut_orta_ustu_2026": 632667, "kura_konut_2026": 433667,
                "kura_isyeri_2026": 21690}
    for col, tot in expected.items():
        log.add(0, "SBB hasar", f"Σ il = rapor toplamı [{col}]", int(df[col].sum()) == tot,
                f"Σ={int(df[col].sum())} rapor={tot}")
    il = load_iller()
    d11 = set(il.query("deprem11 == 1").plaka)
    hasar_iller = set(df.loc[df.konut_acil_agir_yikik_2023.notna(), "il_kodu"])
    log.add(0, "SBB hasar", "hasar sütunları tam olarak deprem11 illerinde dolu", hasar_iller == d11, "")
    disi = set(df.il_kodu) - d11
    log.add(0, "SBB hasar", "kura çekilen deprem11 dışı iller birinci halka komşu",
            disi <= set(il.query("komsu1 == 1").plaka), f"{sorted(disi)}")
    return df.drop(columns=["plaka_chk", "il"]).rename(columns={"il_kodu": "plaka"})
