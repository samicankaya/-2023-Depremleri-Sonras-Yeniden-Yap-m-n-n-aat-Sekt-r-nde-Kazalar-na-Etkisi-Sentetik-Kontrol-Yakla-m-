"""Faz 2 tahmin araçlarının testleri: bağımsız uygulamayla çapraz kontrol ve bilinen etkiyi geri bulma.

Tüm testler benzetim verisi kullanır; gerçek tedavi grubunun sonuç dönemi tahmini burada hesaplanmaz.
"""

import numpy as np
import pandas as pd
import pytest

from deprem_isg import tahmin as T

YILLAR = (2017, 2019, 2020, 2021, 2022, 2023, 2024, 2025)


def benzetim_paneli(n_il=40, n_tedavi=8, etki=0.2, egilim=0.0, olcek=5000.0, tohum=1, yillar=YILLAR,
                    sig_gurultu=None):
    """İl × yıl Poisson paneli. Tedavi illerinde 2024–25'te log etki ``etki``; tedaviye özgü doğrusal eğilim
    ``egilim`` (yıl başına, log ölçek, tüm yıllarda). Sayımlar büyük tutulur, böylece örnekleme gürültüsü küçük."""
    rng = np.random.default_rng(tohum)
    satir = []
    a = rng.normal(0, 0.4, n_il)
    g = {t: rng.normal(0, 0.05) for t in yillar}
    b = rng.normal(0, 0.5, n_il) if sig_gurultu is not None else np.zeros(n_il)
    for i in range(n_il):
        D = i < n_tedavi
        for t in yillar:
            sig = olcek * 20 * np.exp(b[i] + rng.normal(0, 0.3 if sig_gurultu is None else sig_gurultu))
            log_hiz = -3.0 + a[i] + g[t] + D * egilim * (t - 2022) + D * etki * (t in (2024, 2025))
            satir.append(dict(plaka=i + 1, yil=t, sigortali=sig, kaza_g5p=rng.poisson(sig * np.exp(log_hiz))))
    return pd.DataFrame(satir), list(range(1, n_tedavi + 1))


# --------------------------------------------------------------------------- PPML
def test_ppml_statsmodels_ile_ayni():
    sm = pytest.importorskip("statsmodels.api")
    d, tr = benzetim_paneli(n_il=25, n_tedavi=5, olcek=50.0, tohum=7)
    d = d.sort_values(["plaka", "yil"]).reset_index(drop=True)
    ted = d.plaka.isin(tr).to_numpy().astype(float)
    X, isim, _ = T._tasarim(d, ted, "A", YILLAR, 2022)
    r = T.ppml(d.kaza_g5p, X, np.log(d.sigortali), kume=d.plaka, isim=isim)
    m = sm.GLM(d.kaza_g5p.to_numpy(float), X, family=sm.families.Poisson(), offset=np.log(d.sigortali))
    f = m.fit(tol=1e-13, cov_type="cluster", cov_kwds={"groups": d.plaka.to_numpy(), "use_correction": False})
    np.testing.assert_allclose(r.beta, f.params, rtol=0, atol=1e-7)
    G = d.plaka.nunique()
    se_sm = np.sqrt(np.diag(f.cov_params())) * np.sqrt(G / (G - 1))
    np.testing.assert_allclose(np.sqrt(np.diag(r.vcov))[:8], se_sm[:8], rtol=1e-5)


def test_olay_calismasi_bilinen_etkiyi_bulur():
    d, tr = benzetim_paneli(etki=0.2, tohum=3)
    r = T.olay_calismasi(d, tr, model="A")
    assert abs(r.theta - 0.2) < 0.02
    assert all(abs(r.beta[k]) < 0.02 for k in (2017, 2019, 2020, 2021))
    assert r.n_il == 40 and r.n_gozlem == 320


def test_egilim_modeli_B_on_donem_egilimini_ayiklar():
    d, tr = benzetim_paneli(etki=0.1, egilim=0.05, tohum=4)
    a = T.olay_calismasi(d, tr, model="A")
    b = T.olay_calismasi(d, tr, model="B")
    # A eğilimi etkiye katar: 2024–25 ortalamasında 2,5 yıl × 0,05 = +0,125 yanlılık
    assert abs(a.theta - (0.1 + 0.125)) < 0.03
    assert abs(b.theta - 0.1) < 0.03
    assert abs(b.egilim - 0.05) < 0.01


def _uclu(d, tr):
    d2 = d.copy()
    m = d2.plaka.isin(tr) & d2.yil.isin([2024, 2025])
    d2.loc[m, "kaza_g5p"] = d2.loc[m, "kaza_g5p"] * 3
    return d2


def test_imputasyon_egilimi_yalniz_on_donemden_tahmin_eder():
    """İmputasyonda sonra dönem sayımlarını 3 ile çarpmak eğilimi değiştirmez, θ'yı tam log 3 kaydırır."""
    d, tr = benzetim_paneli(etki=0.0, egilim=0.03, tohum=5)
    for model in ("A", "B"):
        r1 = T.imputasyon(d, tr, model=model)
        r2 = T.imputasyon(_uclu(d, tr), tr, model=model)
        if model == "B":
            assert abs(r1.egilim - r2.egilim) < 1e-10
        assert abs((r2.theta - r1.theta) - np.log(3)) < 1e-10


def test_havuz_B_egilimi_sonra_donemden_az_etkilenir():
    """Havuzlanmış PPML'de tedavi illerinin il etkileri sonra dönemi de kullanır: eğilim tam değil, yaklaşık
    sabit kalır (belgelenmiş özellik; bkz. ön-analiz planı denetim tur 2)."""
    d, tr = benzetim_paneli(etki=0.0, egilim=0.03, tohum=5)
    b1 = T.olay_calismasi(d, tr, model="B")
    b2 = T.olay_calismasi(_uclu(d, tr), tr, model="B")
    assert abs(b1.egilim - b2.egilim) < 0.01 * abs(b1.egilim)
    assert abs((b2.theta - b1.theta) - np.log(3)) < 0.01


def test_imputasyon_bilinen_etkiyi_bulur():
    d, tr = benzetim_paneli(etki=0.1, egilim=0.05, tohum=4)
    a = T.imputasyon(d, tr, model="A")
    b = T.imputasyon(d, tr, model="B")
    assert abs(b.theta - 0.1) < 0.03 and abs(b.egilim - 0.05) < 0.01
    assert a.theta > b.theta + 0.08  # eğilimsiz model eğilimi etkiye katar


# --------------------------------------------------------------------------- SDID
def faktor_paneli(n_co=40, n_tr=8, tau=0.15, tohum=11):
    """Etkileşimli sabit etkili log hız paneli; tedavi illeri yüklemede farklı (DiD yanlı, SDID değil)."""
    rng = np.random.default_rng(tohum)
    yillar = list(YILLAR)
    f = np.cumsum(rng.normal(0, 0.08, len(yillar)))
    load = np.r_[rng.normal(0, 1, n_co), rng.normal(1.0, 0.5, n_tr)]
    a = rng.normal(0, 0.5, n_co + n_tr)
    Y = a[:, None] + 0.1 * np.arange(len(yillar))[None, :] + load[:, None] * f[None, :]
    Y += rng.normal(0, 0.01, Y.shape)
    tr = list(range(n_co + 1, n_co + n_tr + 1))
    Y = pd.DataFrame(Y, index=range(1, n_co + n_tr + 1), columns=yillar)
    Y.loc[tr, [2024, 2025]] += tau
    return Y, tr


def test_sdid_agirliklar_simplex():
    Y, tr = faktor_paneli()
    r = T.sdid(Y, tr)
    assert (r.omega >= 0).all() and abs(r.omega.sum() - 1) < 1e-12
    assert (r.lam >= 0).all() and abs(r.lam.sum() - 1) < 1e-12


def test_sdid_bilinen_etkiyi_bulur():
    Y, tr = faktor_paneli(tau=0.15)
    r = T.sdid(Y, tr)
    assert abs(r.tau - 0.15) < 0.03


def test_sdid_kayma_esdegerligi():
    """Tedavi illerinin sonra dönemine c eklemek τ'yu tam c kaydırır (RI ters çevirme varsayımı)."""
    Y, tr = faktor_paneli(tau=0.0)
    r0 = T.sdid(Y, tr)
    Y2 = Y.copy()
    Y2.loc[tr, [2024, 2025]] += 0.37
    assert abs(T.sdid(Y2, tr).tau - r0.tau - 0.37) < 1e-10


def test_sdid_il_sabit_etkisine_duyarsiz():
    Y, tr = faktor_paneli(tau=0.1)
    Y2 = Y.add(pd.Series(np.linspace(-1, 1, len(Y)), index=Y.index), axis=0)
    assert abs(T.sdid(Y2, tr).tau - T.sdid(Y, tr).tau) < 1e-8


def test_fw_agirliklari_scipy_optimumuna_yakin():
    """Frank–Wolfe birim ağırlıkları, aynı amaç fonksiyonunun SLSQP çözümüyle aynı değere ulaşmalı."""
    opt = pytest.importorskip("scipy.optimize")
    Y, tr = faktor_paneli(n_co=15, n_tr=4, tohum=21)
    on = list(T.ON_YILLAR)
    co = ~Y.index.isin(tr)
    M = np.column_stack([Y.loc[co, on].to_numpy().T, Y.loc[tr, on].to_numpy().mean(axis=0)])
    zeta = 0.05
    Mc = M - M.mean(axis=0)
    A, b = Mc[:, :-1], Mc[:, -1]
    n0 = A.shape[0]

    def amac(w):
        e = A @ w - b
        return zeta**2 * (w @ w) + (e @ e) / n0

    w_fw = T._sc_agirlik_fw(M, zeta, min_azalma=1e-8, maxit=200000)
    k = A.shape[1]
    s = opt.minimize(amac, np.full(k, 1 / k), method="SLSQP", bounds=[(0, 1)] * k,
                     constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1}], options={"ftol": 1e-14, "maxiter": 1000})
    assert amac(w_fw) <= s.fun * (1 + 1e-3) + 1e-10


# --------------------------------------------------------------------------- randomizasyon çıkarımı
def test_ri_p_ve_guven_araligi():
    rng = np.random.default_rng(0)
    plasebo = rng.normal(0, 0.1, 9999)
    assert T.ri_p(0.0, plasebo) == pytest.approx(1.0, abs=0.03)
    assert T.ri_p(10.0, plasebo) == pytest.approx(2 / 10000)
    assert T.ri_p(-10.0, plasebo) == pytest.approx(2 / 10000)
    # asimetrik dağılım: p, işaretli kuyruktan hesaplanır
    carpik = np.r_[rng.normal(0, 0.05, 9000), rng.normal(-0.3, 0.05, 999)]
    assert T.ri_p(0.2, carpik) < T.ri_p(-0.2, carpik)
    alt, ust = T.ri_guven_araligi(lambda t0: 0.3 - t0, plasebo)
    q = np.quantile(plasebo, [0.025, 0.975])
    assert alt == pytest.approx(0.3 - q[1], abs=1e-5)
    assert ust == pytest.approx(0.3 - q[0], abs=1e-5)
    assert T.ri_aralik_kayma(0.3, plasebo) == pytest.approx((alt, ust), abs=2e-3)


def test_mde_normal_dagilimda_teorik_degere_yakin():
    rng = np.random.default_rng(1)
    p = rng.normal(0, 0.1, 200000)
    m = T.mde(p)
    assert m["mde_pozitif"] == pytest.approx(0.28, abs=0.01)  # (1,96+0,84)·0,1
    assert m["mde_negatif"] == pytest.approx(0.28, abs=0.01)
    assert m["mde_normal"] == pytest.approx(0.28, abs=0.002)


def test_cekilisler_tekrarlanabilir_ve_yalniz_donor():
    donor = list(range(100, 160))
    c1 = T.plasebo_cekilisleri(donor, 11, 50, tohum=T.TOHUM)
    c2 = T.plasebo_cekilisleri(donor, 11, 50, tohum=T.TOHUM)
    assert (c1 == c2).all() and c1.shape == (50, 11)
    assert set(np.unique(c1)) <= set(donor)
    assert all(len(set(r)) == 11 for r in c1)


def test_2018_ve_2016_varsayilan_orneklemde_yok():
    """kaza_g5p 2018 kayıt kırılması ve 2016 payda kırılması: varsayılan yıl kümesi bunları dışlar (denetim A-03)."""
    d, tr = benzetim_paneli(yillar=(2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025), tohum=9)
    temiz = d[~d.yil.isin([2016, 2018])]
    bozuk = d.copy()
    bozuk.loc[bozuk.yil.isin([2016, 2018]), "kaza_g5p"] *= 7
    for f in (lambda x: T.olay_calismasi(x, tr, model="A"), lambda x: T.olay_calismasi(x, tr, model="B"),
              lambda x: T.imputasyon(x, tr, model="A"), lambda x: T.imputasyon(x, tr, model="B")):
        assert f(bozuk).theta == pytest.approx(f(temiz).theta, abs=1e-12)
        assert f(bozuk).n_gozlem == len(temiz)
    assert 2018 not in T.ON_YILLAR and 2016 not in T.ON_YILLAR


def test_imputasyon_A_referans_2022_havuz_A_ile_ayni_hedef():
    """Plan v0.2: A imputasyonu ön dönem kuklalarıyla 2022'ye bağlanır; havuzlanmış olay çalışmasıyla hemen aynı.
    Taban ön dönem ortalaması olan A0 ise tedaviye özgü eğilim altında farklı (daha yanlı) bir hedef verir."""
    d, tr = benzetim_paneli(etki=0.1, egilim=0.04, tohum=12)
    a = T.imputasyon(d, tr, model="A")
    h = T.olay_calismasi(d, tr, model="A")
    a0 = T.imputasyon(d, tr, model="A0")
    assert abs(a.theta - h.theta) < 0.005
    assert set(a.beta) >= {2017, 2019, 2020, 2021, 2023, 2024, 2025}
    assert a0.theta > a.theta + 0.05
    a3 = T.imputasyon(_uclu(d, tr), tr, model="A")
    assert abs((a3.theta - a.theta) - np.log(3)) < 1e-10


def test_sdid_agrega_bilinen_etki_ve_kayma():
    d, tr = benzetim_paneli(etki=0.15, tohum=13, sig_gurultu=0.01)   # il istihdam payları kararlı
    r = T.sdid_agrega(d, tr)
    assert abs(r.tau - 0.15) < 0.02
    assert len(r.omega) == 32 and abs(r.omega.sum() - 1) < 1e-12
    d2 = _uclu(d, tr)
    assert abs(T.sdid_agrega(d2, tr).tau - r.tau - np.log(3)) < 1e-10
    # ζ tedavi il sayısıyla hesaplanır
    Y = T.log_hiz_matrisi(d[~d.plaka.isin(tr)], yillar=T.ON_YILLAR + T.SONRA_YILLAR)
    assert r.zeta_omega == pytest.approx((8 * 2) ** 0.25 * r.gurultu)


def test_agrega_seri_il_ici_bilesime_duyarli_imputasyon_degil():
    """Tedavi illeri arasında istihdam kayması (düşük hızlı ile doğru) agrega SDID'i yanıltır; il sabit etkili
    imputasyon etkilenmez. Plan v0.2'de C'nin bu sınırlılığı yazılır."""
    d, tr = benzetim_paneli(etki=0.0, tohum=14, sig_gurultu=0.01)
    hiz = d.groupby("plaka").apply(lambda x: (x.kaza_g5p / x.sigortali).mean(), include_groups=False)
    dusuk = [i for i in tr if hiz[i] <= hiz[tr].median()]
    m = d.plaka.isin(dusuk) & d.yil.isin([2024, 2025])
    d.loc[m, ["sigortali", "kaza_g5p"]] = d.loc[m, ["sigortali", "kaza_g5p"]] * 4   # hız aynı, ağırlık 4×
    assert abs(T.imputasyon(d, tr, model="A").theta) < 0.02
    assert T.sdid_agrega(d, tr).tau < -0.05


def test_ri_aralik_p_ile_tutarli():
    """H2b-03: her θ için '0 aralıkta' ⇔ 'ri_p > α'; kayıtlı sınır örneği dahil."""
    rng = np.random.default_rng(3)
    for plasebo in (rng.normal(0, 0.03, 10000), rng.gamma(2.0, 0.02, 10000) - 0.04, rng.normal(0, 1, 999)):
        sirali = np.sort(plasebo)
        adaylar = np.r_[rng.uniform(sirali[0] - 0.1, sirali[-1] + 0.1, 500), sirali[[0, 24, 25, 249, 250, -251, -250, -26, -25, -1]]]
        for th in adaylar:
            lo, hi = T.ri_aralik_kayma(th, plasebo)
            assert (lo <= 0 <= hi) == (T.ri_p(th, plasebo) > 0.05), th


def test_2018_korumasi():
    d, tr = benzetim_paneli(yillar=(2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025), tohum=15)
    yil = (2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025)
    with pytest.raises(ValueError, match="2018"):
        T.imputasyon(d, tr, yillar=yil)
    with pytest.raises(ValueError, match="2018"):
        T.olay_calismasi(d, tr, yillar=yil)
    with pytest.raises(ValueError, match="2018"):
        T.sdid_agrega(d, tr, on_yillar=(2017, 2018, 2019, 2020, 2021, 2022))
    T.imputasyon(d, tr, yillar=yil, izin_2018=True)
    d2 = d.rename(columns={"kaza_g5p": "olum"})
    T.imputasyon(d2, tr, sonuc="olum", yillar=yil)          # ölümde kırılma yok: izinli
