"""Makale şekilleri (birincil sonuç). Girdi: reports/sonuc_birincil.json ve panel. Çıktı: reports/sekil*.png.

Şekil 1: havuzlanmış PPML olay çalışması katsayıları (A, taban 2022) ve B'nin ön dönem doğrusal eğilimi.
Şekil 2: Deprem bölgesi ciddi iş kazası hızı (gözlenen) ve A / B karşı-olgusalları (2023–2025).
"""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

KOK = Path(__file__).resolve().parents[1]
MAVI, TURUNCU, METIN, IKINCIL, IZGARA = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": IKINCIL,
                     "axes.labelcolor": METIN, "xtick.color": IKINCIL, "ytick.color": IKINCIL,
                     "axes.spines.top": False, "axes.spines.right": False})
virgul = FuncFormatter(lambda x, _: f"{x:g}".replace(".", ",").replace("-", "−"))


def _eksen(ax):
    ax.grid(axis="y", color=IZGARA, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(virgul)
    ax.set_xticks([2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025])
    ax.axvspan(2022.5, 2023.5, color="#f2f2f2", zorder=0)
    ax.text(2023, ax.get_ylim()[1], "akut faz", ha="center", va="top", color=IKINCIL, fontsize=8.5)


def sekil1(js):
    o = js["birincil"]["olay_calismasi"]
    b = {int(k): v for k, v in o["beta"].items()}
    se = {int(k): v for k, v in o["se"].items()}
    b[2022], se[2022] = 0.0, 0.0
    yil = sorted(b)
    eg = js["birincil"]["B"]["egilim"]
    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=200)
    t = np.linspace(2017, 2025, 50)
    ax.plot(t, eg * (t - 2022), color=TURUNCU, linewidth=2, linestyle=(0, (5, 3)), zorder=2)
    ax.axhline(0, color=IKINCIL, linewidth=1, zorder=1)
    for y in yil:
        ax.plot([y, y], [b[y] - 1.96 * se[y], b[y] + 1.96 * se[y]], color=MAVI, linewidth=2, zorder=3)
    ax.plot(yil, [b[y] for y in yil], "o", color=MAVI, markersize=7, markeredgecolor="white", markeredgewidth=2,
            zorder=4)
    ax.set_ylim(-0.42, 0.26)
    _eksen(ax)
    ax.text(2025.35, eg * 3, "B'nin ön dönem\ndoğrusal eğilimi\n(+0,054/yıl)", color=METIN, fontsize=8.5, va="center")
    ax.plot([2017.05], [0.21], "o", color=MAVI, markersize=7, markeredgecolor="white", markeredgewidth=2)
    ax.text(2017.25, 0.2, "A: Deprem bölgesi × yıl katsayısı (taban 2022)\nve %95 aralığı (il kümeli SE)",
            color=METIN, fontsize=8.5, va="center")
    ax.set_xlim(2016.6, 2026.7)
    ax.set_ylabel("Ciddi kaza hızı farkı (log, 2022'ye göre)")
    ax.set_title("Şekil 1. Deprem bölgesindeki illerde ciddi iş kazası hızı: olay çalışması", loc="left", fontsize=11,
                 color=METIN)
    fig.text(0.01, 0.01, "Havuzlanmış Poisson, il ve yıl sabit etkili, offset log(zorunlu sigortalı). 2018 kayıt "
             "kırılması nedeniyle yok.\nKümeli SE 11 tedavi kümesiyle aşağı yanlıdır; birincil çıkarım randomizasyon "
             "çıkarımıyladır.", fontsize=7.5, color=IKINCIL)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(KOK / "reports" / "sekil1_olay_calismasi.png")
    plt.close(fig)


def sekil2(js):
    p = pd.read_csv(KOK / "data" / "processed" / "panel_il_yil.csv")
    d = p[(p.deprem11 == 1) & (p.yil != 2018) & (p.yil >= 2017)].groupby("yil")[["kaza_g5p", "sigortali"]].sum()
    hiz = d.kaza_g5p / d.sigortali * 1e5
    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=200)
    ax.plot([2017], [hiz[2017]], "o", color=METIN, markersize=6, markeredgecolor="white", markeredgewidth=1.5, zorder=4)
    on = [2019, 2020, 2021, 2022, 2023, 2024, 2025]
    ax.plot(on, hiz[on], "-o", color=METIN, linewidth=2, markersize=6, markeredgecolor="white", markeredgewidth=1.5,
            zorder=4)
    for m, renk, etiket in (("A", MAVI, "A: karşı-olgusal\n(eğilim yok)"), ("B", TURUNCU, "B: karşı-olgusal\n(ön dönem eğilimi)")):
        be = {int(k): v for k, v in js["birincil"][m]["beta"].items()}
        y = [2022, 2023, 2024, 2025]
        kar = [hiz[2022] if t == 2022 else hiz[t] * np.exp(-be[t]) for t in y]
        ax.plot(y, kar, "--o", color=renk, linewidth=2, markersize=5, zorder=3)
        ax.text(2025.15, kar[-1], etiket, color=METIN, fontsize=8.5, va="center")
    ax.text(2025.15, hiz[2025], "Gözlenen", color=METIN, fontsize=8.5, va="center", fontweight="bold")
    ax.set_ylim(380, 860)
    _eksen(ax)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))
    ax.set_xlim(2016.6, 2026.6)
    ax.set_ylabel("Ciddi iş kazası / 100.000 zorunlu sigortalı")
    ax.set_title("Şekil 2. Deprem bölgesi: gözlenen ve karşı-olgusal ciddi iş kazası hızı", loc="left", fontsize=11,
                 color=METIN)
    fig.text(0.01, 0.01, "Karşı-olgusal = gözlenen × e^(−θ_k), Poisson imputasyon (plan v1 §4.1). 2018 kayıt kırılması "
             "nedeniyle yok. Hızlar il toplamlarından.", fontsize=7.5, color=IKINCIL)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(KOK / "reports" / "sekil2_karsi_olgusal.png")
    plt.close(fig)


if __name__ == "__main__":
    js = json.loads((KOK / "reports" / "sonuc_birincil.json").read_text(encoding="utf-8"))
    sekil1(js)
    sekil2(js)
    print("tamam")
