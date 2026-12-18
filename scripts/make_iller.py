"""config/iller.csv dosyasını kaynaklardan yeniden üretir (tekrarlanabilirlik için).

- plaka + resmi il adı : SGK 2025 yıllığı, Tablo 3.1.4 (A: il kodu, B: il adı)
- nuts3                : Eurostat demo_r_pjanaggr3 etiketleri (TR NUTS3 = il)
- ohal                 : 6 Şubat 2023 depremleri OHAL kapsamındaki 11 il

Çalıştırma:  .venv/Scripts/python scripts/make_iller.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import openpyxl  # noqa: E402
import pandas as pd  # noqa: E402

from deprem_isg.iller import OHAL_ILLERI, norm  # noqa: E402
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
    df["ohal"] = df["plaka"].isin(OHAL_ILLERI).astype(int)
    df = df.sort_values("plaka")[["plaka", "il", "il_norm", "nuts3", "ohal"]]
    CONFIG.mkdir(exist_ok=True)
    df.to_csv(CONFIG / "iller.csv", index=False, encoding="utf-8")
    print(f"config/iller.csv yazıldı: {len(df)} il, OHAL={df.ohal.sum()}")


if __name__ == "__main__":
    main()
