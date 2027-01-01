"""Deprem olmasaydı: deprem bölgesinde 2023–2025 ciddi iş kazası sayısının ML ile karşı-olgusal tahmini.

Nedensel ön-analiz planının parçası değildir; 2027 tahmin modelinin (scripts/tahmin_2027.py) karşı-olgusal
kullanımıdır. Dondurulmuş karar kuralını etkilemez.

Kurulum
- Model, tahmin çalışmasında önceden seçilen iki parçalı rastgele ormandır; burada yeniden seçim yapılmaz.
- Başlangıç yılı 2022 (deprem öncesi son yıl). Model yalnız hedef yılı ≤ 2022 olan satırlarla eğitilir ve 2022
  özelliklerinden 2023 (h=1), 2024 (h=2), 2025 (h=3) sayılarını tahmin eder. Hiçbir özellik deprem bilgisi taşımaz.
- Ulusal bileşen: Türkiye toplamının nasıl seyredeceği, depremden etkilenmeyen 60 ilin (Donör-60) 2022'den hedef
  yılına gerçekleşen toplam log değişimiyle verilir. Komşu-10 taşma riski nedeniyle dışarıda bırakılır.
- Fark = gözlenen − karşı-olgusal (deprem bölgesi toplamı).
- Zaman plasebosu: aynı yöntem deprem öncesi başlangıç yıllarında (2020, 2021) uygulanır; fark sıfıra yakın olmalı.
- Mekân plasebosu: Donör-60'tan rastgele 11 il "deprem bölgesi" sayılır (1000 çekiliş); ulusal bileşen kalan
  donörlerden hesaplanır. Gerçek farkın bu dağılımdaki yeri p değerini verir.

Kullanım: .venv/Scripts/python scripts/deprem_olmasaydi.py
"""
import sys
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))
from deprem_isg.sayi_tahmin import ozellikler, satirlar, egit_tahmin, ulusal_degisim, TOHUM  # noqa: E402

MODEL, TASARIM = "rastgele orman", "goreli"
ham = pd.read_csv(KOK / "data" / "processed" / "panel_il_yil.csv")
p = ozellikler(ham)
grup = ham.drop_duplicates("plaka").set_index("plaka")
DEPREM = sorted(grup.index[grup.deprem11 == 1])
KOMSU = sorted(grup.index[grup.komsu1 == 1])
DONOR = sorted(set(grup.index) - set(DEPREM) - set(KOMSU))
assert (len(DEPREM), len(KOMSU), len(DONOR)) == (11, 10, 60)


def tahmin_tablosu(o, h):
    """Başlangıç o, ufuk h: her il için ulusal bileşensiz tahmin (z_goreli_hat) ve gözlenen değerler."""
    d = satirlar(p, h)
    te, _, _ = egit_tahmin(MODEL, d, o, TASARIM, ulusal_hat=0.0)
    te = te[te["y_hedef"].notna()].copy()
    return te, d


def fark(te, d, o, iller, ulusal_iller):
    ul = ulusal_degisim(d[d["yil"] == o], ulusal_iller).loc[o]
    s = te[te["plaka"].isin(iller)]
    ko = ((s["y"] + 1) * np.exp(s["z_hat"] + ul) - 1).sum()
    return float(s["y_hedef"].sum()), float(ko), float(ul)


rng = np.random.default_rng(TOHUM)
CEKILIS = [sorted(rng.choice(DONOR, 11, replace=False)) for _ in range(1000)]

kayit, plasebo = [], {}
for o, ufuklar in ((2022, (1, 2, 3)), (2021, (1,)), (2020, (1, 2))):
    for h in ufuklar:
        te, d = tahmin_tablosu(o, h)
        g, k, ul = fark(te, d, o, DEPREM, DONOR)
        kayit.append({"baslangic": o, "hedef_yil": o + h, "gozlenen": g, "karsi_olgusal": k,
                      "fark": g - k, "fark_yuzde": g / k - 1, "ulusal_degisim": ul,
                      "tur": "deprem sonrası" if o == 2022 else "zaman plasebosu"})
        pl = []
        for c in CEKILIS:
            gg, kk, _ = fark(te, d, o, c, [x for x in DONOR if x not in c])
            pl.append(gg / kk - 1)
        plasebo[(o, o + h)] = np.array(pl)
        kayit[-1]["p_mekan"] = float(np.mean(np.abs(plasebo[(o, o + h)]) >= abs(kayit[-1]["fark_yuzde"])))
        kayit[-1]["plasebo_p10"], kayit[-1]["plasebo_p90"] = np.quantile(plasebo[(o, o + h)], [0.1, 0.9]).tolist()

r = pd.DataFrame(kayit)
pd.set_option("display.width", 200)
print(r.round(4).to_string(index=False))

# Sigortalı sayısındaki ayrışma (bağlam): deprem bölgesi ve Donör-60, 2022'ye göre
sig = p.groupby(["yil", p["plaka"].isin(DEPREM)])["sigortali"].sum().unstack()
sig_ayrisma = {int(y): float(np.log(sig.loc[y, True] / sig.loc[2022, True]) - np.log(sig.loc[y, False] / sig.loc[2022, False]))
               for y in (2023, 2024, 2025)}
print("sigortalı log ayrışması (deprem bölgesi − diğer iller):", {k: round(v, 3) for k, v in sig_ayrisma.items()})
# Sigortalı artışına göre düzeltilmiş karşı-olgusal: bölgede fazladan çalışan sigortalı kadar kaza da artsaydı
ds_ = r[r.tur == "deprem sonrası"].copy()
ds_["ko_sig_duzeltilmis"] = ds_["karsi_olgusal"] * np.exp(ds_["hedef_yil"].map(sig_ayrisma))
ds_["fark_yuzde_sig_duzeltilmis"] = ds_["gozlenen"] / ds_["ko_sig_duzeltilmis"] - 1
r = r.merge(ds_[["baslangic", "hedef_yil", "ko_sig_duzeltilmis", "fark_yuzde_sig_duzeltilmis"]],
            on=["baslangic", "hedef_yil"], how="left")
kayit = r.to_dict("records")
print(ds_[["hedef_yil", "gozlenen", "ko_sig_duzeltilmis", "fark_yuzde_sig_duzeltilmis"]].round(4).to_string(index=False))

r.to_csv(KOK / "reports" / "deprem_olmasaydi.csv", index=False, float_format="%.5f")
with open(KOK / "reports" / "deprem_olmasaydi.json", "w", encoding="utf-8") as fh:
    json.dump({"sonuclar": kayit, "sigortali_log_ayrisma": sig_ayrisma, "model": MODEL, "tasarim": TASARIM},
              fh, ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- şekil
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
fig, axs = plt.subplots(1, 2, figsize=(10, 3.8), dpi=200, gridspec_kw={"width_ratios": [1.1, 1]})
seri = p[(p.yil != 2018) & p.plaka.isin(DEPREM)].groupby("yil")["y"].sum()
ax = axs[0]
ax.plot(seri.index, seri.values / 1000, marker="o", ms=3.5, color="#1C2430", lw=1.7, label="Gözlenen")
ds = r[r.tur == "deprem sonrası"].sort_values("hedef_yil")
ax.plot([2022, *ds.hedef_yil], [seri[2022] / 1000, *(ds.karsi_olgusal / 1000)], ls="--", marker="o", ms=3.5,
        color="#2B6684", lw=1.6, label="Deprem olmasaydı (ML)")
pp = [plasebo[(2022, y)] for y in ds.hedef_yil]
alt = [k * (1 + np.quantile(x, 0.1)) for k, x in zip(ds.karsi_olgusal, pp)]
ust = [k * (1 + np.quantile(x, 0.9)) for k, x in zip(ds.karsi_olgusal, pp)]
ax.fill_between([2022, *ds.hedef_yil], [seri[2022] / 1000, *np.array(alt) / 1000],
                [seri[2022] / 1000, *np.array(ust) / 1000], color="#2B6684", alpha=0.15, lw=0,
                label="Plasebo %80 bandı")
ax.axvline(2022.5, color="#A8442C", lw=1, ls=":")
ax.text(2022.4, 6, "6 Şubat\n2023", ha="right", color="#A8442C", fontsize=7.5, va="top")
ax.set_xticks([y for y in range(2016, 2026)]); ax.set_xticklabels([f"'{y % 100}" for y in range(2016, 2026)])
ax.set_ylabel("Ciddi iş kazası (bin)")
ax.set_title("a  Deprem bölgesi: gözlenen ve deprem olmasaydı", loc="left", fontsize=9.5, fontweight="bold")
ax.legend(frameon=False, fontsize=8, loc="upper left")

ax = axs[1]
etiket = {(2020, 2021): "2021*", (2020, 2022): "2022*", (2021, 2022): "2022*'", (2022, 2023): "2023",
          (2022, 2024): "2024", (2022, 2025): "2025"}
sira = [(2020, 2021), (2021, 2022), (2020, 2022), (2022, 2023), (2022, 2024), (2022, 2025)]
for i, kk in enumerate(sira):
    x = plasebo[kk] * 100
    ax.scatter(np.full(len(x), i) + rng.uniform(-0.18, 0.18, len(x)), x, s=2, color="#9AA3AD", alpha=0.35, lw=0)
    v = r[(r.baslangic == kk[0]) & (r.hedef_yil == kk[1])].fark_yuzde.iloc[0] * 100
    ax.scatter([i], [v], s=40, color="#A8442C" if kk[0] == 2022 else "#5F6875", zorder=3, edgecolor="white")
ax.axhline(0, color="#1C2430", lw=0.8)
ax.axvline(2.5, color="#C9CED6", lw=0.8)
ax.set_xticks(range(len(sira)))
ax.set_xticklabels(["2021\n(b. 2020)", "2022\n(b. 2021)", "2022\n(b. 2020)", "2023", "2024", "2025"], fontsize=8)
ax.set_ylabel("Gözlenen / karşı-olgusal − 1 (%)")
ax.set_title("b  Fark ve rastgele 11 il plasebosu", loc="left", fontsize=9.5, fontweight="bold")
ax.text(1, ax.get_ylim()[0] + 0.5, "deprem öncesi (zaman plasebosu)", ha="center", va="bottom", fontsize=7.5, color="#5F6875")
ax.text(4, ax.get_ylim()[0] + 0.5, "deprem sonrası", ha="center", va="bottom", fontsize=7.5, color="#A8442C")
for a in axs:
    for sp in ("top", "right"): a.spines[sp].set_visible(False)
fig.tight_layout()
fig.savefig(KOK / "reports" / "sekil_deprem_olmasaydi.png", facecolor="white")
