"""KEŞİFSEL (sonuç görüldükten sonra; sapma kaydı #11) — ön dönem eğiliminin kalıcılığına göre karar kuralının
işletim özellikleri ve güç.

Tur 4 denetimi E-03 ve E-11 (reviews/tur4_hakem.md §3.1). Adımlar:

1. Dondurulmuş 10.000 plasebo çekilişinin (data/interim/plasebo/cekilisler.npy) her birinde sahte tedavi grubunun
   ön dönem eğilimi e (Poisson, il FE + yıl FE + D·(t−2022), yalnız 2017 ve 2019–2022, offset log sigortalı)
   `tahmin.ppml` ile yeniden hesaplanır.
2. Dondurulmuş A ve B plasebo dağılımları e'ye regrese edilir (sapma #5 regresyonu); artıklar eğilime koşullu
   gürültüdür.
3. Deprem bölgesi eğiliminin (e₁₁) 2024–2025'e ρ oranında sürdüğü varsayılır: A'nın sapması +ρ·2,5·e₁₁,
   B'ninki −(1−ρ)·2,5·e₁₁. Her ρ için etkisiz bir grupta (τ = 0) durum olasılıkları, durum 1 için %80 güç veren
   en küçük τ ve P(durum 4 | τ, ρ) tablosu hesaplanır.
4. Gözlenen A ve B'nin etkisiz-eğilimli beklentiden farkı için artık dağılımıyla keşifsel aralık (E-11).

Kullanım: python scripts/kesif_guc_kalicilik.py  →  reports/kesif_guc_kalicilik.md, .json
Önbellek: data/interim/plasebo/egilim_on.npy (git dışı; silinirse yeniden hesaplanır, ≈ 1 dk).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from deprem_isg import tahmin as T  # noqa: E402
from deprem_isg.paths import INTERIM, PROCESSED, REPORTS  # noqa: E402

PL = INTERIM / "plasebo"
RHO = (0.0, 0.2, 1 / 3, 0.39, 0.5, 0.7, 1.0)
TAU = (0.0, 0.05, 0.10, 0.15, 0.20, 0.25)


def on_donem_egilimi(d: pd.DataFrame, tedavi) -> float:
    d = d[d["yil"].isin(T.ON_YILLAR)].sort_values(["plaka", "yil"]).reset_index(drop=True)
    D = d["plaka"].isin(set(tedavi)).to_numpy().astype(float)
    birimler = np.unique(d["plaka"])
    U = (d["plaka"].to_numpy()[:, None] == birimler[None, :]).astype(float)
    yil = d["yil"].to_numpy()
    Ty = np.column_stack([(yil == t).astype(float) for t in T.ON_YILLAR if t != T.REF_YIL])
    X = np.hstack([(D * (yil - T.REF_YIL))[:, None], U, Ty])
    return float(T.ppml(d["kaza_g5p"], X, np.log(d["sigortali"])).beta[0])


def durum(a, b, qa, qb):
    sa = (a > qa[1]) | (a < qa[0])
    sb = (b > qb[1]) | (b < qb[0])
    ay = np.sign(a) == np.sign(b)
    o = np.full(len(a), 4)
    o[ay & sa & sb] = 1
    o[ay & (sa ^ sb)] = 2
    o[ay & ~sa & ~sb] = 3
    return o


def main() -> int:
    p = pd.read_csv(PROCESSED / "panel_il_yil.csv")
    orn = p[(p["deprem11"] == 1) | (p["komsu1"] == 0)]
    don = orn[orn["deprem11"] == 0]
    tedavi = sorted(orn.loc[orn["deprem11"] == 1, "plaka"].unique())
    cek = np.load(PL / "cekilisler.npy")
    PA, PB = np.load(PL / "A_imp.npy"), np.load(PL / "B_imp.npy")
    assert len(cek) == len(PA) == len(PB) == 10_000

    e11 = on_donem_egilimi(orn, tedavi)
    onb = PL / "egilim_on.npy"
    if onb.exists():
        e = np.load(onb)
    else:
        e = np.array([on_donem_egilimi(don, c.tolist()) for c in cek])
        np.save(onb, e)
    yuzdelik = 100 * np.mean(e < e11)

    J = json.loads((REPORTS / "sonuc_birincil.json").read_text(encoding="utf-8"))["birincil"]
    A_obs, B_obs = J["A"]["theta"], J["B"]["theta"]

    X = np.c_[np.ones_like(e), e]
    cA = np.linalg.lstsq(X, PA, rcond=None)[0]
    cB = np.linalg.lstsq(X, PB, rcond=None)[0]
    rA, rB = PA - X @ cA, PB - X @ cB
    qa, qb = np.quantile(PA, [0.025, 0.975]), np.quantile(PB, [0.025, 0.975])
    grid = np.arange(0, 0.5, 0.001)

    isletim = []
    for rho in RHO:
        bA, bB = rho * 2.5 * e11, -(1 - rho) * 2.5 * e11
        d0 = durum(rA + bA, rB + bB, qa, qb)
        t80 = next((t for t in grid if np.mean(durum(rA + bA + t, rB + bB + t, qa, qb) == 1) >= 0.8), np.nan)
        p4 = {t: float(np.mean(np.sign(rA + bA + t) != np.sign(rB + bB + t))) for t in TAU}
        isletim.append({"rho": rho, "sapma_A": bA, "sapma_B": bB, "P_d4_tau0": float(np.mean(d0 == 4)),
                        "P_d1_tau0": float(np.mean(d0 == 1)), "P_d2_tau0": float(np.mean(d0 == 2)),
                        "tau80_d1": float(t80), "P_d4_tau": p4})

    # E-11: etkisiz-eğilimli beklenti ve artıklarla keşifsel aralık
    kesif = {}
    for ad, obs, c, r in (("A", A_obs, cA, rA), ("B", B_obs, cB, rB)):
        m = c[0] + c[1] * e11
        q = np.quantile(r, [0.025, 0.975])
        pz = 2 * min(np.mean(r >= obs - m), np.mean(r <= obs - m))
        kesif[ad] = {"beklenen": float(m), "fark": float(obs - m), "alt": float(obs - m - q[1]),
                     "ust": float(obs - m - q[0]), "p": float(pz)}

    out = {"etiket": "keşifsel, sonuç görüldükten sonra (sapma #11)", "e11": e11, "e11_yuzdelik": yuzdelik,
           "regresyon": {"A": cA.tolist(), "B": cB.tolist(), "artik_sd": [float(rA.std()), float(rB.std())]},
           "ima_edilen_rho": {"A": float(cA[1] / 2.5), "B": float(1 + cB[1] / 2.5)},
           "isletim": isletim, "kesif_aralik": kesif}
    (REPORTS / "kesif_guc_kalicilik.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")

    f = lambda x, k=3: f"{x:+.{k}f}".replace(".", ",").replace("-", "−")  # noqa: E731
    g = lambda x, k=3: f"{x:.{k}f}".replace(".", ",")  # noqa: E731
    md = ["# Keşifsel: eğilim kalıcılığına göre güç ve karar kuralının işletim özellikleri (sapma #11)", "",
          "**Keşifsel; sonuç görüldükten sonra hesaplanmıştır.** Tur 4 denetimi E-03, E-11.", "",
          f"- Deprem bölgesi ön dönem eğilimi e₁₁ = {g(e11, 4)} (plasebo dağılımının %{g(yuzdelik, 2)} yüzdeliği).",
          f"- Plasebo regresyonu: A = {f(cA[0], 4)} + {g(cA[1], 4)}·e, B = {f(cB[0], 4)} {f(cB[1], 4)}·e; artık SD "
          f"{g(rA.std(), 4)} / {g(rB.std(), 4)}.",
          f"- Karşılaştırma illerinde ima edilen kalıcılık: A'dan ρ ≈ {g(cA[1] / 2.5, 2)}, B'den ρ ≈ "
          f"{g(1 + cB[1] / 2.5, 2)}.", "",
          "| ρ | A sapması | B sapması | P(durum 4 \\| τ=0) | P(durum 1 \\| τ=0) | Durum 1 için %80 güç τ (log) |",
          "|---|---|---|---|---|---|"]
    for r in isletim:
        md.append(f"| {g(r['rho'], 2)} | {f(r['sapma_A'])} | {f(r['sapma_B'])} | {g(r['P_d4_tau0'])} | "
                  f"{g(r['P_d1_tau0'])} | {g(r['tau80_d1'])} (%{g(100 * (np.exp(r['tau80_d1']) - 1), 1)}) |")
    md += ["", "P(durum 4 | τ, ρ):", "", "| ρ \\ τ | " + " | ".join(g(t, 2) for t in TAU) + " |",
           "|---" * (len(TAU) + 1) + "|"]
    for r in isletim:
        md.append(f"| {g(r['rho'], 2)} | " + " | ".join(g(r["P_d4_tau"][t]) for t in TAU) + " |")
    md += ["", "Etkisiz ama deprem bölgesi eğilimli bir grupta beklenen değer ve gözlenenin farkı (artıklarla %95 "
           "aralık):", ""]
    for ad, k in kesif.items():
        md.append(f"- {ad}: beklenen {f(k['beklenen'])}, fark {f(k['fark'])}, [{f(k['alt'])}; {f(k['ust'])}], "
                  f"p ≈ {g(k['p'], 2)}")
    en_buyuk_20 = max(r["P_d4_tau"][0.20] for r in isletim)
    md += ["", "**Yorum.** Değiştirilebilirlik altındaki MDE (%12,1) eğilim bilinirken geçerli değildir. Eşik "
           "eğilimin kalıcılığına bağlı olarak ≈ %10 (tam kalıcılık) ile ≈ %25 (kalıcılık yok) arasında, "
           "karşılaştırma illerinde gözlenen kalıcılıkta ≈ %20'dir. Etkisiz bir grupta 'belirsiz' sonuç olasılığı "
           "%51–98'dir; kural yanlış pozitife karşı koruyucudur (P(durum 1 | τ=0) ≤ 0,03). Gözlenen durum 4, "
           f"ρ ne olursa olsun τ ≥ 0,20 log (+%22) ile bağdaşmaz (en büyük olasılık {g(en_buyuk_20)})."]
    (REPORTS / "kesif_guc_kalicilik.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
