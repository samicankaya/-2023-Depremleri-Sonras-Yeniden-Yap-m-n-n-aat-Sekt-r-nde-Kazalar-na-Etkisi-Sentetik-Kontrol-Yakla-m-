"""Faz 2 tahmin araçları.

İçerik:
- ``ppml``: Poisson sabit etkiler tahmini (IRLS), offset ve il kümeli sandviç SE ile.
- ``olay_calismasi``: ön-analiz planı §4'teki A (eğilimsiz) ve B (ön dönemde tahmin edilen, tedavi grubuna özgü
  doğrusal eğilim) modelleri.
- ``sdid``: sentetik fark-içinde-farklar (Arkhangelsky vd., 2021); ağırlıklar R ``synthdid`` paketinin
  Frank–Wolfe algoritmasıyla aynı adımlarla bulunur.
- ``plasebo_dagilimi``, ``ri_p``, ``ri_guven_araligi``, ``mde``: donör havuzunda yer değiştirmeye dayalı
  randomizasyon çıkarımı ve güç hesabı.

Kör kural: fonksiyonlar tedavi grubunu argüman olarak alır. Gerçek tedavi grubunun sonuç dönemi tahmini, ön-analiz
planı dondurulmadan çalıştırılmaz (bkz. ``scripts/tahmin.py``); dondurma öncesi yalnız donör içi plasebo çalışır.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

ON_YILLAR = (2017, 2019, 2020, 2021, 2022)  # 2018 kaza_g5p için kayıt kırılması nedeniyle dışarıda
REF_YIL = 2022
AKUT_YIL = 2023
SONRA_YILLAR = (2024, 2025)
TOHUM = 20230206


# --------------------------------------------------------------------------- Poisson (PPML)
@dataclass
class PoissonSonuc:
    beta: np.ndarray
    mu: np.ndarray
    isim: list[str]
    vcov: np.ndarray | None = None
    iterasyon: int = 0

    def katsayi(self, ad: str) -> float:
        return float(self.beta[self.isim.index(ad)])

    def se(self, ad: str) -> float:
        i = self.isim.index(ad)
        return float(np.sqrt(self.vcov[i, i]))


def ppml(y, X, offset=None, kume=None, isim=None, tol=1e-12, maxit=200) -> PoissonSonuc:
    """Poisson sözde-olabilirlik tahmini (log bağ), IRLS ile.

    ``kume`` verilirse il kümeli sandviç kovaryans hesaplanır: B·(Σ_g s_g s_gᵀ)·B · G/(G−1),
    B = (Xᵀ diag(μ) X)⁻¹, s_g = Σ_{i∈g} x_i (y_i − μ_i).
    """
    y = np.asarray(y, float)
    X = np.asarray(X, float)
    n, k = X.shape
    off = np.zeros(n) if offset is None else np.asarray(offset, float)
    mu = (y + y.mean()) / 2.0
    eta = np.log(mu)
    beta = np.zeros(k)
    dev_eski = np.inf
    for it in range(1, maxit + 1):
        z = eta - off + (y - mu) / mu
        sw = np.sqrt(mu)
        beta, *_ = np.linalg.lstsq(X * sw[:, None], z * sw, rcond=None)
        eta = X @ beta + off
        mu = np.exp(eta)
        with np.errstate(divide="ignore", invalid="ignore"):
            dev = 2.0 * np.sum(np.where(y > 0, y * np.log(y / mu), 0.0) - (y - mu))
        if abs(dev - dev_eski) <= tol * (abs(dev) + 1.0):
            break
        dev_eski = dev
    else:
        raise RuntimeError("PPML yakınsamadı")
    vcov = None
    if kume is not None:
        kume = np.asarray(kume)
        bread = np.linalg.pinv((X * mu[:, None]).T @ X)
        skor = X * (y - mu)[:, None]
        gruplar, ters = np.unique(kume, return_inverse=True)
        S = np.zeros((len(gruplar), k))
        np.add.at(S, ters, skor)
        G = len(gruplar)
        vcov = bread @ (S.T @ S) @ bread * G / (G - 1)
    return PoissonSonuc(beta, mu, list(isim) if isim else [f"x{j}" for j in range(k)], vcov, it)


# --------------------------------------------------------------------------- yıl koruması
SIDDET_SONUCLARI = ("kaza_g", "gig_gun")  # 2018 şiddet kırılımı bozuk (kayıt kırılması)


def _yil_korumasi(sonuc: str, yillar, izin_2018: bool) -> None:
    """2018 şiddet kırılımına bağlı sonuçlar (kaza_g*, gig_gun) için 2018 yalnız açık izinle kullanılır (H2b-08)."""
    if 2018 in set(yillar) and str(sonuc).startswith(SIDDET_SONUCLARI) and not izin_2018:
        raise ValueError(f"{sonuc}: 2018 şiddet kırılımı bozuk; yıl kümesinde 2018 var (izin_2018=True ile açılır)")


# --------------------------------------------------------------------------- olay çalışması
@dataclass
class OlaySonuc:
    model: str
    theta: float
    beta: dict[int, float]
    se: dict[int, float] = field(default_factory=dict)
    theta_se: float | None = None
    egilim: float | None = None
    n_gozlem: int = 0
    n_il: int = 0
    il_theta: dict[int, float] = field(default_factory=dict)   # imputasyon: il başına θ_i (yalnız betimsel/eşit ağırlık)


def _tasarim(d: pd.DataFrame, tedavi: np.ndarray, model: str, yillar, ref: int):
    """Birim ve yıl sabit etkileri + tedavi terimleri. ``tedavi`` d satırlarıyla hizalı 0/1 dizi."""
    birimler = np.unique(d["plaka"].to_numpy())
    bi = np.searchsorted(birimler, d["plaka"].to_numpy())
    U = np.zeros((len(d), len(birimler)))
    U[np.arange(len(d)), bi] = 1.0
    yil = d["yil"].to_numpy()
    yfe = [t for t in sorted(set(yil)) if t != ref]
    T = np.column_stack([(yil == t).astype(float) for t in yfe])
    sutun, ad = [], []
    if model == "A":
        for k in yillar:
            if k != ref:
                sutun.append(tedavi * (yil == k))
                ad.append(f"b{k}")
    elif model == "B":
        sutun.append(tedavi * (yil - ref))
        ad.append("egilim")
        for k in yillar:
            if k > ref:
                sutun.append(tedavi * (yil == k))
                ad.append(f"b{k}")
    else:
        raise ValueError(model)
    D = np.column_stack(sutun)
    X = np.hstack([D, U, T])
    isim = ad + [f"il{b}" for b in birimler] + [f"y{t}" for t in yfe]
    return X, isim, len(ad)


def olay_calismasi(
    d: pd.DataFrame,
    tedavi_iller,
    sonuc: str = "kaza_g5p",
    payda: str = "sigortali",
    model: str = "A",
    yillar=ON_YILLAR + (AKUT_YIL,) + SONRA_YILLAR,
    ref: int = REF_YIL,
    sonra=SONRA_YILLAR,
    kumeli_se: bool = True,
    izin_2018: bool = False,
) -> OlaySonuc:
    """Poisson FE olay çalışması; θ = sonra yıllarındaki β'ların ortalaması (log ölçek).

    ``d`` yalnız analiz örneğindeki illeri içermelidir (tedavi + kontrol); yıl filtresi burada uygulanır.
    """
    _yil_korumasi(sonuc, yillar, izin_2018)
    d = d[d["yil"].isin(yillar)].sort_values(["plaka", "yil"]).reset_index(drop=True)
    tedavi = d["plaka"].isin(set(tedavi_iller)).to_numpy().astype(float)
    if tedavi.sum() == 0 or tedavi.sum() == len(d):
        raise ValueError("tedavi ya da kontrol grubu boş")
    X, isim, nd = _tasarim(d, tedavi, model, yillar, ref)
    r = ppml(d[sonuc], X, np.log(d[payda]), kume=d["plaka"] if kumeli_se else None, isim=isim)
    beta = {int(a[1:]): r.beta[j] for j, a in enumerate(isim[:nd]) if a.startswith("b")}
    se = {int(a[1:]): float(np.sqrt(r.vcov[j, j])) for j, a in enumerate(isim[:nd]) if a.startswith("b")} \
        if r.vcov is not None else {}
    theta = float(np.mean([beta[k] for k in sonra])) if sonra else float("nan")
    theta_se = None
    if r.vcov is not None and sonra:
        w = np.zeros(len(isim))
        for k in sonra:
            w[isim.index(f"b{k}")] = 1.0 / len(sonra)
        theta_se = float(np.sqrt(w @ r.vcov @ w))
    eg = r.katsayi("egilim") if model == "B" else None
    return OlaySonuc(model, theta, beta, se, theta_se, eg, len(d), d["plaka"].nunique())


def imputasyon(
    d: pd.DataFrame,
    tedavi_iller,
    sonuc: str = "kaza_g5p",
    payda: str = "sigortali",
    model: str = "A",
    yillar=ON_YILLAR + (AKUT_YIL,) + SONRA_YILLAR,
    ref: int = REF_YIL,
    sonra=SONRA_YILLAR,
    izin_2018: bool = False,
) -> OlaySonuc:
    """Poisson imputasyon tahmincisi (Borusyak–Jaravel–Spiess tarzı).

    Model yalnız tedavi görmemiş gözlemlerde kurulur (kontrol illerinin tüm yılları + tedavi illerinin ``ref`` ve
    öncesi): il FE + yıl FE ve
      A : + D·1[t = k], k < ref (karşılaştırma tabanı ``ref`` yılı; plan v0.2 birincil),
      B : + D·(t − ref) (tedavi grubuna özgü doğrusal eğilim, yalnız ön dönemden),
      A0: ek terim yok (taban ön dönem ortalaması; yalnız sağlamlık).
    Tedavi illerinin ``ref`` sonrası yılları için karşı-olgusal μ̂ tahmin edilir; β_k = log(Σ_i y_ik / Σ_i μ̂_ik),
    θ = ``sonra`` ortalaması. Sabit çarpımsal etki altında θ tam olarak kayar (RI ters çevirmesi kapalı biçimli).
    """
    _yil_korumasi(sonuc, yillar, izin_2018)
    d = d[d["yil"].isin(yillar)].sort_values(["plaka", "yil"]).reset_index(drop=True)
    D = d["plaka"].isin(set(tedavi_iller)).to_numpy()
    yil = d["yil"].to_numpy()
    tedavili = D & (yil > ref)
    e = d[~tedavili]
    birimler = np.unique(e["plaka"])
    yfe = [t for t in sorted(set(e["yil"])) if t != ref]
    on_kukla = [k for k in sorted(set(e["yil"])) if k < ref]

    def X_of(f: pd.DataFrame):
        U = (f["plaka"].to_numpy()[:, None] == birimler[None, :]).astype(float)
        Ty = np.column_stack([(f["yil"].to_numpy() == t).astype(float) for t in yfe])
        parca = [U, Ty]
        Df = f["plaka"].isin(set(tedavi_iller)).to_numpy()
        fy = f["yil"].to_numpy()
        if model == "B":
            parca.insert(0, (Df * (fy - ref))[:, None])
        elif model == "A":   # referans ref: tedavi × ön dönem yıl kuklaları (ref hariç)
            parca.insert(0, np.column_stack([(Df & (fy == k)).astype(float) for k in on_kukla]))
        elif model != "A0":  # A0: karşılaştırma tabanı ön dönem ortalaması (yalnız sağlamlık)
            raise ValueError(model)
        return np.hstack(parca).astype(float)

    r = ppml(e[sonuc], X_of(e), np.log(e[payda]))
    f = d[tedavili]
    mu = np.exp(X_of(f) @ r.beta + np.log(f[payda].to_numpy()))
    beta = {}
    for k in sorted(set(f["yil"])):
        m = f["yil"].to_numpy() == k
        beta[int(k)] = float(np.log(f[sonuc].to_numpy()[m].sum() / mu[m].sum()))
    theta = float(np.mean([beta[k] for k in sonra]))
    eg = float(r.beta[0]) if model == "B" else None
    if model == "A":
        beta.update({int(k): float(r.beta[j]) for j, k in enumerate(on_kukla)})
    # il başına θ_i = ortalama_k log(y_ik / μ̂_ik), k ∈ sonra (sıfır sayımda −inf olur; çağıran karar verir)
    fs = f["yil"].isin(sonra).to_numpy()
    with np.errstate(divide="ignore"):
        lo = np.log(f[sonuc].to_numpy()[fs] / mu[fs])
    il_theta = {int(k): float(v) for k, v in pd.Series(lo).groupby(f["plaka"].to_numpy()[fs]).mean().items()}
    return OlaySonuc(model + "-imp", theta, beta, {}, None, eg, len(d), d["plaka"].nunique(), il_theta)


# --------------------------------------------------------------------------- SDID
def _fw_adim(A, x, b, eta):
    Ax = A @ x
    yarim_grad = (Ax - b) @ A + eta * x
    i = int(np.argmin(yarim_grad))
    dx = -x.copy()
    dx[i] = 1.0 - x[i]
    if np.all(dx == 0):
        return x
    derr = A[:, i] - Ax
    adim = -(yarim_grad @ dx) / (derr @ derr + eta * (dx @ dx))
    return x + min(1.0, max(0.0, adim)) * dx


def _sc_agirlik_fw(Y, zeta, intercept=True, x=None, min_azalma=1e-3, maxit=1000):
    """R synthdid::sc.weight.fw karşılığı. Y: satırlar gözlem, son sütun hedef; simplex üzerinde ağırlık."""
    Y = np.asarray(Y, float)
    n0, t0 = Y.shape[0], Y.shape[1] - 1
    x = np.full(t0, 1.0 / t0) if x is None else np.asarray(x, float)
    if intercept:
        Y = Y - Y.mean(axis=0)
    A, b = Y[:, :t0], Y[:, t0]
    eta = n0 * zeta**2
    degerler = []
    t = 0
    while t < maxit and (t < 2 or degerler[-2] - degerler[-1] > min_azalma**2):
        t += 1
        x = _fw_adim(A, x, b, eta)
        hata = Y @ np.append(x, -1.0)
        degerler.append(zeta**2 * (x @ x) + (hata @ hata) / n0)
    return x


def _seyrelt(v):
    v = np.where(v <= v.max() / 4.0, 0.0, v)
    return v / v.sum()


@dataclass
class SdidSonuc:
    tau: float
    omega: pd.Series
    lam: pd.Series
    zeta_omega: float
    gurultu: float


def sdid(Y: pd.DataFrame, tedavi_iller, on_yillar=ON_YILLAR, sonra_yillar=SONRA_YILLAR,
         n_tedavi_zeta: int | None = None) -> SdidSonuc:
    """Sentetik fark-içinde-farklar (blok tasarım: tüm tedavi birimleri aynı anda).

    ``Y``: satırlar il (plaka), sütunlar yıl; sonuç (ör. log hız). Yalnız ``on_yillar`` ve ``sonra_yillar``
    kullanılır (2023 akut yılı tanım gereği dışarıda bırakılabilir). Düzenlileştirme ve iki aşamalı Frank–Wolfe
    (100 iterasyon → seyreltme → 10.000 iterasyon) R ``synthdid`` varsayılanlarıyla aynıdır.
    """
    on, so = list(on_yillar), list(sonra_yillar)
    tr = Y.index.isin(set(tedavi_iller))
    Yco_on = Y.loc[~tr, on].to_numpy(float)
    Yco_so = Y.loc[~tr, so].to_numpy(float)
    Ytr_on = Y.loc[tr, on].to_numpy(float)
    Ytr_so = Y.loc[tr, so].to_numpy(float)
    n1, t1 = tr.sum(), len(so)
    if n1 == 0 or (~tr).sum() == 0:
        raise ValueError("tedavi ya da kontrol grubu boş")
    gurultu = float(np.std(np.diff(Yco_on, axis=1), ddof=1))
    zeta_om = ((n_tedavi_zeta or n1) * t1) ** 0.25 * gurultu
    zeta_la = 1e-6 * gurultu
    min_az = 1e-5 * gurultu

    # zaman ağırlıkları λ: kontrol illerinde ön dönem → sonra dönem ortalaması
    Ml = np.column_stack([Yco_on, Yco_so.mean(axis=1)])
    lam = _sc_agirlik_fw(Ml, zeta_la, min_azalma=min_az, maxit=100)
    lam = _sc_agirlik_fw(Ml, zeta_la, x=_seyrelt(lam), min_azalma=min_az, maxit=10000)
    # birim ağırlıkları ω: ön dönemde kontrol illeri → tedavi ortalaması
    Mo = np.column_stack([Yco_on.T, Ytr_on.mean(axis=0)])
    om = _sc_agirlik_fw(Mo, zeta_om, min_azalma=min_az, maxit=100)
    om = _sc_agirlik_fw(Mo, zeta_om, x=_seyrelt(om), min_azalma=min_az, maxit=10000)

    tr_fark = Ytr_so.mean() - Ytr_on.mean(axis=0) @ lam
    co_fark = om @ Yco_so.mean(axis=1) - om @ (Yco_on @ lam)
    tau = float(tr_fark - co_fark)
    return SdidSonuc(tau, pd.Series(om, index=Y.index[~tr]), pd.Series(lam, index=on), zeta_om, gurultu)


def sdid_agrega(d: pd.DataFrame, tedavi_iller, sonuc="kaza_g5p", payda="sigortali", on_yillar=ON_YILLAR,
                sonra_yillar=SONRA_YILLAR, izin_2018: bool = False) -> SdidSonuc:
    """Plan v0.2 C: tedavi serisi = tedavi illerinin agregası log(Σy/Σpayda·1e5) (tek satır), kontroller tek tek il.
    ζ, tedavi il sayısıyla (N_tr·T_post)^{1/4}·σ̂ hesaplanır. ``d`` tedavi + kontrol illerini içermelidir."""
    yil = list(on_yillar) + list(sonra_yillar)
    _yil_korumasi(sonuc, yil, izin_2018)
    d = d[d["yil"].isin(yil)]
    tr = d["plaka"].isin(set(tedavi_iller))
    Y = log_hiz_matrisi(d[~tr], sonuc, payda)
    g = d[tr].groupby("yil")[[sonuc, payda]].sum()
    Y.loc[-1] = np.log(g[sonuc] / g[payda] * 1e5).reindex(Y.columns).to_numpy()
    return sdid(Y, [-1], on_yillar, sonra_yillar, n_tedavi_zeta=int(tr.groupby(d["plaka"]).first().sum()))


def log_hiz_matrisi(d: pd.DataFrame, sonuc="kaza_g5p", payda="sigortali", yillar=None) -> pd.DataFrame:
    """İl × yıl log(sonuç/payda·1e5) matrisi. Sıfır sayım varsa hata verir (log tanımsız)."""
    if yillar is not None:
        d = d[d["yil"].isin(yillar)]
    if (d[sonuc] <= 0).any():
        raise ValueError(f"{sonuc} sıfır ya da negatif değer içeriyor; log hız tanımsız")
    v = np.log(d[sonuc] / d[payda] * 1e5)
    return v.groupby([d["plaka"], d["yil"]]).first().unstack("yil")


# --------------------------------------------------------------------------- randomizasyon çıkarımı
def plasebo_cekilisleri(donorler, n_tedavi: int, n_cekilis: int, tohum: int = TOHUM) -> np.ndarray:
    """Donör havuzundan yerine koymadan n_tedavi'lik rastgele gruplar (satır = çekiliş, sıralı plakalar)."""
    rng = np.random.default_rng(tohum)
    donorler = np.sort(np.asarray(list(donorler)))
    return np.array([np.sort(rng.choice(donorler, n_tedavi, replace=False)) for _ in range(n_cekilis)])


def plasebo_dagilimi(tahminci, cekilisler) -> np.ndarray:
    """tahminci(sahte_tedavi_iller) → θ. Her çekilişte yalnız donör verisi kullanılmalıdır."""
    return np.array([tahminci(c) for c in cekilisler], float)


def ri_p(theta: float, plasebo: np.ndarray) -> float:
    """İki yönlü randomizasyon p değeri (asimetrik dağılıma uygun, plan v0.2 §5):
    p = min{1, 2·min[(1 + #{θ_p ≥ θ})/(R + 1), (1 + #{θ_p ≤ θ})/(R + 1)]}."""
    p = np.asarray(plasebo, float)
    R = len(p)
    ust = (1 + np.sum(p >= theta)) / (R + 1)
    alt = (1 + np.sum(p <= theta)) / (R + 1)
    return float(min(1.0, 2 * min(ust, alt)))


def ri_aralik_kayma(theta: float, plasebo: np.ndarray, alfa: float = 0.05) -> tuple[float, float]:
    """Kayma tam olduğunda (imputasyon, SDID) ``ri_p`` testinin ters çevrilmiş hâli (kapalı biçim).

    H0(τ0) ``ri_p(θ − τ0) ≤ α`` ise reddedilir. s sıralı plasebo, m = ⌊α(R+1)/2⌋ − 1 (0 tabanlı) ise kabul bölgesi
    s[m] ≤ θ − τ0 ≤ s[R−m−1], yani aralık [θ − s[R−m−1], θ − s[m]]. Böylece "0 aralıkta" ⇔ "p > α" (tur 2b H2b-03;
    ``np.quantile`` ara değeri bu denkliği bozuyordu).
    """
    s = np.sort(np.asarray(plasebo, float))
    R = len(s)
    m = int(np.floor(alfa * (R + 1) / 2)) - 1
    if m < 0:
        raise ValueError("çekiliş sayısı bu α için yetersiz")
    return float(theta - s[R - m - 1]), float(theta - s[m])


def ri_guven_araligi(theta_ayarli, plasebo: np.ndarray, alfa: float = 0.05, aralik=(-3.0, 3.0), tol=1e-6):
    """Test tersine çevrilerek güven aralığı.

    ``theta_ayarli(τ0)``: tedavi illerinin sonra dönem sonuçlarından sabit etki τ0 (log ölçek) çıkarılmış veriyle
    yeniden hesaplanan θ. H0(τ0) reddedilmez ⇔ q_{α/2} ≤ θ_ayarli(τ0) ≤ q_{1−α/2} (plasebo nicelikleri).
    θ_ayarli(τ0), τ0'da azalan varsayılır; sınırlar ikiye bölme ile bulunur.
    """
    q_alt, q_ust = np.quantile(plasebo, [alfa / 2, 1 - alfa / 2])

    def kok(hedef):
        a, b = aralik
        fa = theta_ayarli(a) - hedef
        fb = theta_ayarli(b) - hedef
        if fa * fb > 0:
            raise ValueError("arama aralığı kökü içermiyor")
        while b - a > tol:
            m = (a + b) / 2
            fm = theta_ayarli(m) - hedef
            if fa * fm <= 0:
                b, fb = m, fm
            else:
                a, fa = m, fm
        return (a + b) / 2

    return kok(q_ust), kok(q_alt)


def mde(plasebo: np.ndarray, alfa: float = 0.05, guc: float = 0.80) -> dict:
    """Plasebo dağılımından en küçük saptanabilir etki (log ölçek), sabit kayma modeli altında (plan v0.2 §5).

    Test θ > q_{1−α/2} ya da θ < q_{α/2} ise reddeder. MDE⁺ = q_{1−α/2} − q_{1−güç}, MDE⁻ = q_{güç} − q_{α/2}
    (büyüklük). Karşılaştırma için normal yaklaşım (z_{1−α/2}+z_güç)·sd.
    """
    from statistics import NormalDist

    p = np.asarray(plasebo, float)
    q_alt, q_ust = np.quantile(p, [alfa / 2, 1 - alfa / 2])
    c = float(q_ust)
    tau_pos = float(q_ust - np.quantile(p, 1 - guc))
    tau_neg = float(np.quantile(p, guc) - q_alt)
    z = NormalDist().inv_cdf(1 - alfa / 2) + NormalDist().inv_cdf(guc)
    return {
        "kritik": c,
        "mde_pozitif": tau_pos,
        "mde_negatif": tau_neg,
        "mde_normal": z * float(np.std(p, ddof=1)),
        "sd": float(np.std(p, ddof=1)),
        "ortalama": float(p.mean()),
    }
