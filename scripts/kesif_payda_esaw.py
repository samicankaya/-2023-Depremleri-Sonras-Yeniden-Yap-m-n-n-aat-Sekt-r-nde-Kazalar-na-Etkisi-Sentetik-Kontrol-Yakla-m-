"""KEŞİFSEL (sonuç görüldükten sonra; sapma kaydı #10) — payda zamanlaması ve ESAW tanımı duyarlılığı.

Tur 4 denetimi E-02 ve E-08 (reviews/tur4_hakem.md §3.5, §3.8). Birincil A ve B imputasyon kestiricileri
(`tahmin.imputasyon`) değiştirilmeden, yalnız maruziyet (payda) ya da sonuç sütunu değiştirilerek yeniden koşulur:

- birincil: payda = SGK Tablo 1.10 sigortalı stoku (referans ayı yayımlanmış metaveride yok; yıl sonu varsayımı);
- S_geo: √(S_{t−1}·S_t), yıl sonu stoku varsayılarak yıl içi ortalama maruziyet yaklaşımı;
- S_geo17: aynı, ancak 2017'de 2016 stoku (kapsam kırılması) kullanılmadan yalnız S_2017;
- ESAW: sonuç = 4 gün + 5 gün ve üzeri (ESAW "üç günden uzun iş göremezlik" karşılığı), payda birincil.

Önceden belirlenmiş aktif 4/1-a paydası satırı `reports/sonuc_saglamlik.json`'dan okunur (yeniden hesaplanmaz).
Karar kuralı işarete dayandığından yeni randomizasyon çıkarımı yapılmaz; tablo yalnız nokta tahminlerini ve
işarete göre karar durumunu verir.

Kullanım: python scripts/kesif_payda_esaw.py  →  reports/kesif_payda_esaw.md, .json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from deprem_isg import tahmin as T  # noqa: E402
from deprem_isg.paths import PROCESSED, REPORTS  # noqa: E402


def orneklem() -> tuple[pd.DataFrame, list[int]]:
    p = pd.read_csv(PROCESSED / "panel_il_yil.csv").sort_values(["plaka", "yil"])
    d = p[(p["deprem11"] == 1) | (p["komsu1"] == 0)].copy()
    assert d["plaka"].nunique() == 71
    S = d["sigortali"].astype(float)
    S_once = d.groupby("plaka")["sigortali"].shift(1).astype(float)
    d["S_geo"] = np.sqrt(S_once * S)
    d["S_geo17"] = np.where(d["yil"] == 2017, S, d["S_geo"])
    d["kaza_esaw"] = d["kaza_g4"] + d["kaza_g5p"]
    tedavi = sorted(d.loc[d["deprem11"] == 1, "plaka"].unique())
    assert len(tedavi) == 11
    return d, tedavi


def satir(d, tedavi, sonuc, payda) -> dict:
    a = T.imputasyon(d, tedavi, sonuc=sonuc, payda=payda, model="A")
    b = T.imputasyon(d, tedavi, sonuc=sonuc, payda=payda, model="B")
    durum = 4 if np.sign(a.theta) != np.sign(b.theta) else "aynı işaret (RI gerekir)"
    return {"A": a.theta, "B": b.theta, "egilim": b.egilim, "durum": durum}


def main() -> int:
    d, tedavi = orneklem()
    tanimlar = [
        ("birincil", "Birincil: Tablo 1.10 stoku, sonuç 5+ gün", "kaza_g5p", "sigortali"),
        ("S_geo", "Payda √(S_{t−1}·S_t)", "kaza_g5p", "S_geo"),
        ("S_geo17", "Payda √(S_{t−1}·S_t), 2017'de yalnız S_2017", "kaza_g5p", "S_geo17"),
        ("esaw", "Sonuç 4 gün + 5+ gün (ESAW karşılığı)", "kaza_esaw", "sigortali"),
    ]
    sonuc = {k: dict(ad=ad, **satir(d, tedavi, s, pay)) for k, ad, s, pay in tanimlar}
    # birincil satır sonuc_birincil.json ile aynı olmalı (kodun değişmediğinin sınaması)
    J = json.loads((REPORTS / "sonuc_birincil.json").read_text(encoding="utf-8"))
    A0 = J["birincil"]["A"]["theta"]
    B0 = J["birincil"]["B"]["theta"]
    assert abs(sonuc["birincil"]["A"] - A0) < 1e-8 and abs(sonuc["birincil"]["B"] - B0) < 1e-8, (A0, B0)

    S = json.loads((REPORTS / "sonuc_saglamlik.json").read_text(encoding="utf-8"))
    ak = S["analizler"]["payda_aktif"]["ri"]
    aktif = {k: {"theta": ak[k]["theta"], "p": ak[k]["p"]} for k in ("A", "B")}

    (REPORTS / "kesif_payda_esaw.json").write_text(
        json.dumps({"etiket": "keşifsel, sonuç görüldükten sonra (sapma #10)", "tanimlar": sonuc,
                    "aktif_payda_onceden_belirlenmis": aktif}, ensure_ascii=False, indent=2, default=float),
        encoding="utf-8", newline="\n")

    v = lambda x: f"{x:+.3f}".replace(".", ",").replace("-", "−")  # noqa: E731
    md = ["# Keşifsel: payda zamanlaması ve ESAW tanımı duyarlılığı (sapma #10)", "",
          "**Keşifsel; sonuç görüldükten sonra hesaplanmıştır.** Tur 4 denetimi E-02 ve E-08. Birincil A/B kodu "
          "değişmeden yalnız payda ya da sonuç sütunu değiştirildi. Karar kuralı işarete dayandığı için yeni RI "
          "yapılmadı.", "",
          "| Tanım | A | B | B eğilimi | Durum |", "|---|---|---|---|---|"]
    for k, r in sonuc.items():
        md.append(f"| {r['ad']} | {v(r['A'])} | {v(r['B'])} | {str(round(r['egilim'], 4)).replace('.', ',')} | {r['durum']} |")
    md += ["", "Önceden belirlenmiş aktif 4/1-a paydası (plan §10.3, ön dönem 2019–2022; `sonuc_saglamlik.md` "
           "analiz 3)" + f": A {v(aktif['A']['theta'])} (p {aktif['A']['p']:.4f}), B {v(aktif['B']['theta'])} "
           f"(p {aktif['B']['p']:.2f}), durum 4.".replace("0.", "0,"), "",
           "**Yorum.** Durum her tanımda 4. B'nin negatif büyüklüğü paydaya duyarlı: makul payda varyantlarında "
           "−0,003 ile −0,030 arasında. Sigortalı sayısının referans ayı (yıl sonu ya da yıllık ortalama) SGK "
           "metaverisinden doğrulanamamıştır."]
    (REPORTS / "kesif_payda_esaw.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
