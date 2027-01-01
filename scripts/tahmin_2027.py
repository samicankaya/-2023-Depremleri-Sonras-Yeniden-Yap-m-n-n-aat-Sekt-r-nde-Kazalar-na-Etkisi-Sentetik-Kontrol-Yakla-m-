"""İl bazında ciddi iş kazası SAYISI tahmini: 2026 (1 yıl sonrası) ve 2027 (2 yıl sonrası).

Nedensel ön-analiz planının parçası değildir; ayrı bir tahmin modülüdür.

Kurulum
- Birim il × yıl. Hedef: h yıl sonraki ciddi kaza sayısının bugüne oranı, z = log((y[t+h]+1)/(y[t]+1)).
  Tahmin edilen sayı = (y[t]+1)·exp(ẑ) − 1.
- Özellikler yalnız t yılında (ve t−1'de) bilinen bilgilerdir.
- 2018 ciddi kaza sayısı kayıt kırılımı nedeniyle kullanılmaz (hedef de özellik de olamaz).
- Geriye dönük test: başlangıç yılı o için model yalnız hedef yılı ≤ o olan satırlarla eğitilir ve o yılının
  özelliklerinden o+h yılını tahmin eder (gelecek bilgisi sızmaz).
- Model seçimi: 2 yıl sonrası testlerinde (hedef 2023–2025) en düşük ortalama WAPE. Seçim 2026/2027 tahminlerine
  bakılmadan yapılır; betik seçimi kendisi uygular.

Kullanım: .venv/Scripts/python scripts/tahmin_2027.py
"""
import sys
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))
from deprem_isg.sayi_tahmin import (OZ, MODELLER, TOHUM, ozellikler, olcutler,  # noqa: E402
                                    satirlar as _satirlar, egit_tahmin)

p = ozellikler(pd.read_csv(KOK / "data" / "processed" / "panel_il_yil.csv"))


def satirlar(h):
    return _satirlar(p, h)


# ---------------------------------------------------------------- geriye dönük test
BASLANGIC = {1: [2021, 2022, 2023, 2024], 2: [2021, 2022, 2023]}
kayit, artiklar = [], {}
TASARIMLAR = ["dogrudan", "goreli"]
for h, oo in BASLANGIC.items():
    d = satirlar(h)
    for tas in TASARIMLAR:
      for ad in MODELLER:
        if tas == "goreli" and "kıyas" in ad:
            continue                      # kıyaslar tasarımdan bağımsız; bir kez hesaplanır
        for o in oo:
            te, _, _ = egit_tahmin(ad, d, o, tas)
            te = te[te["y_hedef"].notna()]
            r = olcutler(te) | {"h": h, "model": ad, "tasarim": tas, "hedef_yil": o + h}
            rb = olcutler(te[te["deprem_bolgesi"] == 1])
            r["deprem_bolgesi_toplam_hata"] = rb["toplam_hata"]
            kayit.append(r)
            artiklar.setdefault((h, tas, ad), []).append(pd.DataFrame({
                "y": te["y"].values,
                "artik": np.log1p(te["y_hedef"]).values - np.log1p(te["y_hat"].clip(lower=0)).values}))
bt = pd.DataFrame(kayit)
K = ["h", "tasarim", "model"]
ozet = bt.groupby(K)[["MAE", "RMSE", "WAPE", "toplam_hata"]].mean().reset_index()
ozet["toplam_hata_mutlak"] = bt.assign(a=bt["toplam_hata"].abs()).groupby(K)["a"].mean().values
ozet["deprem_bolgesi_hata_mutlak"] = bt.assign(a=bt["deprem_bolgesi_toplam_hata"].abs()).groupby(K)["a"].mean().values
ml = ozet[(ozet["h"] == 2) & ~ozet["model"].str.contains("kıyas")].sort_values("WAPE")
secilen_tasarim, secilen_ana = ml.iloc[0]["tasarim"], ml.iloc[0]["model"]   # kural: 2 yıl sonrası en düşük WAPE
secilen = {"tasarim": secilen_tasarim, "model": secilen_ana}

# ---------------------------------------------------------------- nihai tahminler (başlangıç 2025)
cikti, onem = [], None
for h, yil in ((1, 2026), (2, 2027)):
    d = satirlar(h)
    te, m, tr = egit_tahmin(secilen_ana, d, 2025, secilen_tasarim)
    # %80 aralık: geriye dönük test artıklarının il büyüklüğü grubuna göre 10. ve 90. yüzdelikleri
    art = pd.concat(artiklar[(h, secilen_tasarim, secilen_ana)])
    SINIR = [0, 500, 2000, np.inf]          # 2025'te ciddi kaza sayısı: küçük / orta / büyük il
    art["grup"] = pd.cut(art["y"], SINIR, labels=False)
    te["grup"] = pd.cut(te["y"], SINIR, labels=False)
    q = art.groupby("grup")["artik"].quantile([0.10, 0.90]).unstack()
    te["alt_80"] = ((te["y_hat"] + 1) * np.exp(te["grup"].map(q[0.10])) - 1).clip(lower=0)
    te["ust_80"] = (te["y_hat"] + 1) * np.exp(te["grup"].map(q[0.90])) - 1
    print(h, "aralık yüzdelikleri (log):", q.round(3).to_dict())
    te["tahmin_yili"] = yil
    cikti.append(te[["plaka", "il", "deprem_bolgesi", "tahmin_yili", "y", "y_hat", "alt_80", "ust_80"]])
tah = pd.concat(cikti)


# ---------------------------------------------------------------- permütasyon önemi (dış örnek, 2 yıl sonrası testleri)
def permutasyon_onemi(ad, tas, h=2, tekrar=30):
    d = satirlar(h)
    rng = np.random.RandomState(TOHUM)
    artis = {c: [] for c in OZ}
    for o in BASLANGIC[h]:
        te, m, _ = egit_tahmin(ad, d, o, tas)
        te = te[te["y_hedef"].notna()]
        def wape(X):
            yh = (te["y"].values + 1) * np.exp(m.predict(X)) - 1
            return np.abs(yh - te["y_hedef"].values).sum() / te["y_hedef"].sum()
        taban = wape(te[OZ])
        for c in OZ:
            for _ in range(tekrar):
                X = te[OZ].copy(); X[c] = rng.permutation(X[c].values)
                artis[c].append(wape(X) - taban)
    return pd.Series({c: np.mean(v) for c, v in artis.items()}).sort_values(ascending=False)


onem = permutasyon_onemi(secilen_ana, secilen_tasarim)
onem.to_csv(KOK / "reports" / "tahmin_2027_onem.csv", header=["wape_artisi"], index_label="ozellik", float_format="%.5f")
print(onem.round(4).head(10).to_string())
tah = tah.rename(columns={"y": "ciddi_kaza_2025", "y_hat": "tahmin"})
tah.to_csv(KOK / "reports" / "tahmin_2027.csv", index=False, float_format="%.1f")

with open(KOK / "reports" / "tahmin_2027.json", "w", encoding="utf-8") as fh:
    json.dump({"backtest": kayit, "secilen": secilen, "secilen_ana": secilen_ana}, fh, ensure_ascii=False, indent=1)
print(ozet.round(4).to_string())
print("seçilen", secilen)
for yil in (2026, 2027):
    t = tah[tah.tahmin_yili == yil]
    print(yil, "Türkiye", round(t.tahmin.sum()), "deprem bölgesi", round(t[t.deprem_bolgesi == 1].tahmin.sum()),
          "2025:", int(t.ciddi_kaza_2025.sum()))


# ---------------------------------------------------------------- şekil
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
fig, axs = plt.subplots(1, 2, figsize=(10, 3.8), dpi=200, gridspec_kw={"width_ratios": [1.15, 1]})
ETIKET = {("dogrudan", "sabit (kıyas)"): "Kıyas: geçen yıl aynen",
          ("dogrudan", "ulusal eğilim (kıyas)"): "Kıyas: ulusal ortalama artış",
          ("dogrudan", "ridge"): "Ridge (tek parça)", ("dogrudan", "rastgele orman"): "Rastgele orman (tek parça)",
          ("dogrudan", "gradyan artırma"): "Gradyan artırma (tek parça)",
          ("goreli", "ridge"): "Ridge (iki parça)", ("goreli", "rastgele orman"): "Rastgele orman (iki parça)",
          ("goreli", "gradyan artırma"): "Gradyan artırma (iki parça)"}
o2 = ozet[ozet.h == 2].copy(); o1 = ozet[ozet.h == 1].set_index(["tasarim", "model"])["WAPE"]
o2["etiket"] = [ETIKET[(a, b)] for a, b in zip(o2.tasarim, o2.model)]
o2 = o2.sort_values("WAPE", ascending=False)
yy = np.arange(len(o2))
renk = ["#A8442C" if (t, m) == (secilen_tasarim, secilen_ana) else ("#9AA3AD" if "kıyas" in m else "#2B6684")
        for t, m in zip(o2.tasarim, o2.model)]
axs[0].barh(yy, o2.WAPE * 100, color=renk, height=0.62)
axs[0].scatter([o1[(t, m)] * 100 for t, m in zip(o2.tasarim, o2.model)], yy, marker="|", s=120, color="#1C2430",
               zorder=3, label="1 yıl sonrası")
axs[0].set_yticks(yy); axs[0].set_yticklabels(o2.etiket)
for i, v in enumerate(o2.WAPE * 100):
    axs[0].text(v + 0.3, i, f"%{v:.1f}".replace(".", ","), va="center", fontsize=8)
axs[0].set_xlabel("Geriye dönük test hatası, WAPE (%)")
axs[0].set_title("a  Model karşılaştırması (çubuk: 2 yıl sonrası)", loc="left", fontsize=9.5, fontweight="bold")
axs[0].legend(loc="upper right", frameon=False, fontsize=8)
seri = p[p.yil != 2018].groupby("yil")["y"].sum()
db = p[(p.yil != 2018) & (p.deprem_bolgesi == 1)].groupby("yil")["y"].sum()
for s_, ad, r in ((seri, "Türkiye", "#1C2430"), (db * 10, "Deprem bölgesi (×10)", "#A8442C")):
    axs[1].plot(s_.index, s_.values / 1000, marker="o", ms=3, color=r, lw=1.6, label=ad)
    sec = tah[tah.deprem_bolgesi == 1] if "Deprem" in ad else tah
    f = sec.groupby("tahmin_yili")["tahmin"].sum() * (10 if "Deprem" in ad else 1)
    axs[1].plot([2025, *f.index], [s_[2025] / 1000, *(f.values / 1000)], ls="--", marker="o", ms=3, color=r, lw=1.4)
axs[1].axvspan(2025.5, 2027.5, color="#ECE7DC", lw=0)
axs[1].text(2026.5, axs[1].get_ylim()[0] + 2, "tahmin", ha="center", va="bottom", fontsize=8, color="#5F6875")
axs[1].set_xticks(range(2016, 2028)); axs[1].set_xticklabels([f"'{y % 100}" for y in range(2016, 2028)])
axs[1].set_ylabel("Ciddi iş kazası (bin)")
axs[1].set_title("b  Ciddi kaza sayısı: gözlenen ve tahmin", loc="left", fontsize=9.5, fontweight="bold")
axs[1].legend(frameon=False, fontsize=8, loc="upper left")
for ax in axs:
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
fig.tight_layout()
fig.savefig(KOK / "reports" / "sekil_tahmin_2027.png", facecolor="white")
