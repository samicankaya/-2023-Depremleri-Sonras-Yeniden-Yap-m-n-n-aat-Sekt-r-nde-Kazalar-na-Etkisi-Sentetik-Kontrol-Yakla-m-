"""config/iller.csv dosyasını kaynaklardan yeniden üretir (tekrarlanabilirlik için).

- plaka + resmi il adı : SGK 2025 yıllığı, Tablo 3.1.4 (A: il kodu, B: il adı)
- nuts3                : Eurostat demo_r_pjanaggr3 etiketleri (TR NUTS3 = il)
- deprem11             : analiz tedavi grubu — 6 Şubat 2023 depremlerinden etkilenen 11 il
- ohal10               : resmî OHAL (CK 6785, RG 08.02.2023/32098) — 10 il, Elazığ yok
- komsu1               : tedavi grubuna sınır komşusu olan tedavi dışı iller (birinci halka);
                         OSM il sınırlarında (geo/tr-cities-utf8.json) en az 1 ortak köşe noktası
                         (Diyarbakır–Muş sınırı yalnız 1 ortak noktayla görünüyor)

Çalıştırma:  .venv/Scripts/python scripts/make_iller.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import openpyxl  # noqa: E402
import pandas as pd  # noqa: E402

from deprem_isg.iller import DEPREM11, OHAL10, norm  # noqa: E402
from deprem_isg.paths import CONFIG, RAW, RAW_EXTERNAL  # noqa: E402


def sgk_il_listesi() -> pd.DataFrame:
    f = next((RAW / "2025").glob("*3-1*.xlsx"))
    ws = openpyxl.load_workbook(f, read_only=True, data_only=True)["Tablo 3.1.4 (4a)"]
    rows = []
    for r in ws.iter_rows(values_only=True):
        kod, ad = r[0], r[1]
        if kod is None or ad is None:
            continue
        try:
            plaka = int(str(kod).strip())
        except ValueError:
            continue
        if 1 <= plaka <= 81:
            rows.append((plaka, str(ad).strip()))
    df = pd.DataFrame(rows, columns=["plaka", "il"]).drop_duplicates()
    if len(df) != 81 or df.plaka.nunique() != 81:
        raise ValueError(f"SGK il listesi 81 değil: {len(df)}")
    return df


def eurostat_nuts3() -> dict[str, str]:
    d = json.loads((RAW_EXTERNAL / "eurostat" / "demo_r_pjanaggr3.json").read_text(encoding="utf-8"))
    labels = d["dimension"]["geo"]["category"]["label"]
    out = {norm(lbl): code for code, lbl in labels.items() if code.startswith("TR") and len(code) == 5}
    if len(out) != 81:
        raise ValueError(f"Eurostat TR NUTS3 81 değil: {len(out)}")
    return out


def _coords(c, out: set) -> None:
    if isinstance(c[0], (int, float)):
        out.add((round(c[0], 3), round(c[1], 3)))
    else:
        for x in c:
            _coords(x, out)


def komsular(treated: set[int], plaka_by_norm: dict[str, int]) -> set[int]:
    g = json.loads((RAW_EXTERNAL / "geo" / "tr-cities-utf8.json").read_text(encoding="utf-8"))
    pts = {}
    for f in g["features"]:
        s: set = set()
        _coords(f["geometry"]["coordinates"], s)
        pts[plaka_by_norm[norm(f["properties"]["name"])]] = s
    if len(pts) != 81:
        raise ValueError(f"GeoJSON 81 il değil: {len(pts)}")
    return {p for p, s in pts.items() if p not in treated
            and any(len(s & pts[t]) >= 1 for t in treated)}


def main() -> None:
    df = sgk_il_listesi()
    df["il_norm"] = df["il"].map(norm)
    n3 = eurostat_nuts3()
    df["nuts3"] = df["il_norm"].map(n3)
    missing = df[df.nuts3.isna()]
    if not missing.empty:
        raise ValueError(f"NUTS3 eşleşmeyen iller: {missing.il.tolist()}")
    if df.nuts3.nunique() != 81:
        raise ValueError("NUTS3 eşleşmesi birebir değil")
    df["deprem11"] = df["plaka"].isin(DEPREM11).astype(int)
    df["ohal10"] = df["plaka"].isin(OHAL10).astype(int)
    k = komsular(set(DEPREM11), dict(zip(df.il_norm, df.plaka)))
    df["komsu1"] = df["plaka"].isin(k).astype(int)
    df = df.sort_values("plaka")[["plaka", "il", "il_norm", "nuts3", "deprem11", "ohal10", "komsu1"]]
    CONFIG.mkdir(exist_ok=True)
    df.to_csv(CONFIG / "iller.csv", index=False, encoding="utf-8")
    print(f"config/iller.csv yazıldı: {len(df)} il, deprem11={df.deprem11.sum()}, ohal10={df.ohal10.sum()}, "
          f"komşu={df.komsu1.sum()} {df.loc[df.komsu1 == 1, 'il'].tolist()}")


if __name__ == "__main__":
    main()
