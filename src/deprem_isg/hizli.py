"""Poisson imputasyon (A, B) için hızlı yol: yoğun IRLS yerine blok koordinat güncellemeleri (iteratif oransal uyum).

``tahmin.imputasyon`` ile aynı modeli (yalnız tedavi görmemiş gözlemlerde il FE + yıl FE + A: D×1[t=k], k < ref;
B: D×(t − ref); offset log payda) ve aynı θ'yı verir; Poisson log-olabilirliği içbükey olduğundan blok
güncellemeleri aynı tekil en çok olabilirlik çözümüne yakınsar. Yalnız çok sayıda plasebo çekilişi için (tam sayım,
donör leave-one-out) kullanılır; ``tests/test_hizli.py`` referans uygulamayla 1e-8 düzeyinde eşitliği sınar.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import tahmin as T


class Panel:
    """Bir spesifikasyon için il × yıl dizileri (Y sayım, N payda)."""

    def __init__(self, d: pd.DataFrame, sonuc="kaza_g5p", payda="sigortali", yillar=None, ref=T.REF_YIL,
                 sonra=T.SONRA_YILLAR, izin_2018=False):
        yillar = tuple(yillar) if yillar is not None else T.ON_YILLAR + (T.AKUT_YIL,) + T.SONRA_YILLAR
        T._yil_korumasi(sonuc, yillar, izin_2018)
        d = d[d["yil"].isin(yillar)]
        self.birimler = np.array(sorted(d["plaka"].unique()))
        self.yillar = np.array(sorted(d["yil"].unique()))
        Y = d.pivot(index="plaka", columns="yil", values=sonuc).reindex(index=self.birimler, columns=self.yillar)
        N = d.pivot(index="plaka", columns="yil", values=payda).reindex(index=self.birimler, columns=self.yillar)
        if Y.isna().any().any() or N.isna().any().any():
            raise ValueError("dengesiz panel")
        self.Y, self.N = Y.to_numpy(float), N.to_numpy(float)
        self.ref, self.sonra = ref, tuple(sonra)
        self.t = self.yillar - ref
        self.sonra_j = [int(np.where(self.yillar == k)[0][0]) for k in sonra]
        self.on_j = [j for j, k in enumerate(self.yillar) if k < ref]
        self.ref_j = int(np.where(self.yillar == ref)[0][0])
        self.indeks = {p: i for i, p in enumerate(self.birimler)}


def imputasyon_hizli(P: Panel, tedavi_iller, model: str = "A", tol: float = 1e-12, maxit: int = 100) -> float:
    """Newton–Raphson; il sabit etkileri Schur tümleyeniyle elenir (her adımda yalnız ≈ 10 × 10 sistem)."""
    U, Tn = P.Y.shape
    D = np.zeros(U, bool)
    D[[P.indeks[p] for p in tedavi_iller]] = True
    post = P.yillar > P.ref
    M = ~(D[:, None] & post[None, :])               # tedavi görmemiş hücreler (tahmine girenler)
    Y, N = P.Y, P.N
    # θ'nın tasarımı: yıl FE (ref hariç) + A: D×1[t=k], k < ref | B: D×(t − ref)
    yfe = [j for j in range(Tn) if j != P.ref_j]
    Z = [np.broadcast_to((np.arange(Tn) == j)[None, :], (U, Tn)).astype(float) for j in yfe]
    if model == "A":
        Z += [(D[:, None] & (np.arange(Tn) == j)[None, :]).astype(float) for j in P.on_j]
    elif model == "B":
        Z += [np.where(D[:, None], P.t[None, :], 0.0).astype(float)]
    else:
        raise ValueError(model)
    Z = np.stack(Z, axis=-1)                          # U × T × K
    Mf = M.astype(float)
    Ym = Y * Mf
    a = np.log(Ym.sum(1) / (N * Mf).sum(1))
    th = np.zeros(Z.shape[-1])
    logN = np.log(N)
    for _ in range(maxit):
        mu = np.exp(a[:, None] + Z @ th + logN) * Mf
        r = Ym - mu
        sa = r.sum(1)
        st = np.einsum("itk,it->k", Z, r)
        ha = mu.sum(1)
        hat = np.einsum("itk,it->ik", Z, mu)
        htt = np.einsum("itk,itl,it->kl", Z, Z, mu)
        S = htt - hat.T @ (hat / ha[:, None])
        dth = np.linalg.solve(S, st - hat.T @ (sa / ha))
        da = (sa - hat @ dth) / ha
        th += dth
        a += da
        if max(np.abs(dth).max(), np.abs(da).max()) < tol:
            break
    else:
        raise RuntimeError("yakınsamadı")
    mu = np.exp(a[:, None] + Z @ th + logN)            # tüm hücreler; tedavi sonrası hücrelerde karşı-olgusal
    return float(np.mean([np.log(Y[D, j].sum() / mu[D, j].sum()) for j in P.sonra_j]))
