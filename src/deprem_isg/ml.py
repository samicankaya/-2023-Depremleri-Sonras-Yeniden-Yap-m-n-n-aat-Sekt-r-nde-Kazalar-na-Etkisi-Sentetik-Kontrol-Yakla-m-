"""Makine öğrenmesi karşı-olgusal tahmini (ön-analiz planı ML eki, `docs/on_analiz_plani_v1_ek_ml.md`).

Fikir: tedavi görmemiş illerde, taban yılına (ref) kadarki il özelliklerinden ref sonrası ciddi kaza hızı değişimini
tahmin etmeyi öğren; öğrenilen ilişkiyi deprem bölgesine uygulayıp "deprem olmasaydı" hızını üret.
Özellikler yalnız ref ve öncesinden gelir (tedaviden etkilenen değişken yok). Hedef y_ik = log hız_ik − log hız_i,ref.
Karşı-olgusal sayı μ̂_ik = payda_ik · hız_i,ref · exp(ŷ_ik); θ_k = log(Σ_i y_ik / Σ_i μ̂_ik) (imputasyonla aynı ölçek).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LassoCV, RidgeCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

TOHUM = 20230206
SEKTORLER = ("madencilik", "imalat", "ulastirma")   # inşaat payı ayrıca `insaat_payi` olarak var


def _log_hiz(p, sonuc="kaza_g5p", payda="sigortali"):
    return np.log(p[sonuc] / p[payda] * 1e5)


def ozellikler(p: pd.DataFrame, sektor: pd.DataFrame, t17: pd.DataFrame, ref: int, on: tuple) -> pd.DataFrame:
    """İl başına özellik matrisi; yalnız ``on`` yılları (≤ ref) kullanılır."""
    assert max(on) == ref and 2018 not in on
    q = p[p.yil.isin(on)].copy()
    q["lr"] = _log_hiz(q)
    q["lk"] = _log_hiz(q, "kaza")
    piv = lambda c: q.pivot(index="plaka", columns="yil", values=c)  # noqa: E731
    lr, lk = piv("lr"), piv("lk")
    t = np.array(on, float) - ref

    def egim(m):
        tc = t - t.mean()
        return (m.to_numpy() - m.to_numpy().mean(1, keepdims=True)) @ tc / (tc @ tc)

    r = p[p.yil == ref].set_index("plaka")
    X = pd.DataFrame(index=lr.index)
    X["lr_ref"] = lr[ref]
    X["lr_egim"] = egim(lr)
    X["lr_ort_fark"] = lr[ref] - lr.mean(1)
    X["lr_son_degisim"] = lr[ref] - lr[on[-2]]
    X["lk_ref"] = lk[ref]
    X["lk_egim"] = egim(lk)
    ol = q.groupby("plaka")[["olum", "sigortali"]].sum()
    X["lolum"] = np.log((ol.olum + 0.5) / ol.sigortali * 1e5)
    X["insaat_payi"] = r["insaat_payi"]
    X["insaat_payi_degisim"] = r["insaat_payi"] - p[p.yil == on[0]].set_index("plaka")["insaat_payi"]
    X["lsig"] = np.log(r["sigortali"])
    X["sig_buyume"] = (np.log(r["sigortali"]) - np.log(p[p.yil == on[0]].set_index("plaka")["sigortali"])) / (ref - on[0])
    X["sig_nufus"] = r["sigortali_nufus"]
    X["lgsyh_kisi"] = np.log(r["gsyh_kisi_pps"])
    tt = t17[t17.yil == ref].set_index("plaka")
    X["stajyer_cirak_payi"] = (tt.t17_stajyer + tt.t17_cirak) / tt.t17_zorunlu
    s = sektor[sektor.yil == ref].pivot(index="plaka", columns="grup", values="sigortali")
    for g in SEKTORLER:
        X[f"pay_{g}"] = s[g] / s.sum(1)
    if X.isna().any().any():
        raise ValueError(f"eksik özellik: {X.columns[X.isna().any()].tolist()}")
    return X


def hedef(p: pd.DataFrame, ref: int, yillar: tuple) -> pd.DataFrame:
    q = p[p.yil.isin((ref,) + tuple(yillar))].copy()
    q["lr"] = _log_hiz(q)
    m = q.pivot(index="plaka", columns="yil", values="lr")
    return pd.DataFrame({k: m[k] - m[ref] for k in yillar})


def ogreniciler() -> dict:
    """Önceden sabitlenmiş öğrenici kümesi (hiperparametreler ek planda; düzenlileştirme iç CV ile)."""
    alf = np.logspace(-3, 3, 25)
    return {
        "ortalama": None,   # referans: ağırlıklı donör ortalama değişimi (A'nın ML karşılığı)
        "ridge": lambda: make_pipeline(StandardScaler(), RidgeCV(alphas=alf)),
        "lasso": lambda: make_pipeline(StandardScaler(), LassoCV(alphas=np.logspace(-4, 0, 25), cv=5,
                                                                 max_iter=50_000, random_state=TOHUM)),
        "orman": lambda: RandomForestRegressor(n_estimators=300, min_samples_leaf=5, max_features=0.5,
                                               random_state=TOHUM, n_jobs=1),
        "gbm": lambda: GradientBoostingRegressor(n_estimators=300, learning_rate=0.02, max_depth=2, subsample=0.7,
                                                 min_samples_leaf=5, random_state=TOHUM),
    }


def tahmin_et(ad: str, X_e, y_e, w_e, X_t) -> np.ndarray:
    if ad == "ortalama":
        return np.full(len(X_t), np.average(y_e, weights=w_e))
    m = ogreniciler()[ad]()
    son = m.steps[-1][0] if hasattr(m, "steps") else None
    kw = {f"{son}__sample_weight": w_e} if son else {"sample_weight": w_e}
    m.fit(X_e, y_e, **kw)
    return m.predict(X_t)


class Veri:
    """Bir (ref, ön yıllar, hedef yılları) düzeni için hazır diziler."""

    def __init__(self, p, sektor, t17, ref: int, on: tuple, yillar: tuple, iller):
        self.X = ozellikler(p, sektor, t17, ref, on).loc[list(iller)]
        self.Y = hedef(p, ref, yillar).loc[list(iller)]
        self.yillar = tuple(yillar)
        r = p[p.yil == ref].set_index("plaka")
        self.w = r.loc[list(iller), "sigortali"].to_numpy(float)
        self.hiz_ref = np.exp(_log_hiz(r.loc[list(iller)])).to_numpy()
        pv = lambda c: p[p.yil.isin(yillar)].pivot(index="plaka", columns="yil", values=c).loc[list(iller)]  # noqa
        self.sayi, self.payda = pv("kaza_g5p"), pv("sigortali")
        self.iller = list(iller)
        self.idx = {x: i for i, x in enumerate(self.iller)}


def theta_ml(V: Veri, ad: str, egitim, tedavi) -> tuple[float, dict]:
    e = [V.idx[x] for x in egitim]
    t = [V.idx[x] for x in tedavi]
    Xv = V.X.to_numpy(float)
    th = {}
    for k in V.yillar:
        yhat = tahmin_et(ad, Xv[e], V.Y[k].to_numpy()[e], V.w[e], Xv[t])
        mu = V.payda[k].to_numpy()[t] * V.hiz_ref[t] / 1e5 * np.exp(yhat)
        th[k] = float(np.log(V.sayi[k].to_numpy()[t].sum() / mu.sum()))
    return float(np.mean(list(th.values()))), th


def loo_cv(V: Veri, ad: str, iller) -> float:
    """Ağırlıklı LOO-CV hatası (hedef yılları üzerinden ortalama; ağırlık ref yılı sigortalı)."""
    ix = [V.idx[x] for x in iller]
    Xv = V.X.to_numpy(float)
    hata = []
    for k in V.yillar:
        y = V.Y[k].to_numpy()
        e2 = []
        for j in ix:
            e = [i for i in ix if i != j]
            e2.append((tahmin_et(ad, Xv[e], y[e], V.w[e], Xv[[j]])[0] - y[j]) ** 2)
        hata.append(np.average(e2, weights=V.w[ix]))
    return float(np.mean(hata))
