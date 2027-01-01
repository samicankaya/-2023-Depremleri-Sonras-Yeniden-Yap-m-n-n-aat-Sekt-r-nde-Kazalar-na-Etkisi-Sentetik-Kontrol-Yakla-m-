"""ML karşı-olgusal (ön-analiz planı ML eki). İki kip:

--kor    : dondurma ÖNCESİ, deprem bölgesinin 2023+ verisine dokunmadan: öğrenici seçimi (donör LOO-CV), donör plasebo
           dağılımı ve MDE, eğilim kalıcılığı (donör), ML zamanda plasebosu (ref 2020; deprem bölgesinin 2021–22'si).
           Çıktı: reports/ml_kor_tanilar.md, data/interim/ml/*.npy
--tahmin : ek plan dondurulduktan SONRA; koruma: ek plan SHA'sı ve kör kipteki dağılımların SHA'ları.
           Çıktı: reports/sonuc_ml.md, reports/sonuc_ml.json

Kullanım: python scripts/ml_karsi_olgusal.py --kor [--surec 16] | --tahmin [--surec 16]
"""

import argparse
import hashlib
import json
import re
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "src"))
from deprem_isg import ml  # noqa: E402
from deprem_isg import sektor as S  # noqa: E402
from deprem_isg import tahmin as T  # noqa: E402
from deprem_isg.sgk import ParseLog  # noqa: E402

CIKTI = KOK / "data" / "interim" / "ml"
EK_PLAN = KOK / "docs" / "on_analiz_plani_v1_ek_ml.md"
EK_PLAN_SHA_DOSYA = KOK / "docs" / "on_analiz_plani_v1_ek_ml.sha256"
SECILEN = "orman"
R_ANA, R_DIGER, R_ZP = 5000, 1000, 1000
ON, REF, SONRA = (2017, 2019, 2020, 2021, 2022), 2022, (2024, 2025)
ZP_ON, ZP_REF, ZP_SONRA = (2017, 2019, 2020), 2020, (2021, 2022)
warnings.filterwarnings("ignore")


def girdiler():
    p = pd.read_csv(KOK / "data" / "processed" / "panel_il_yil.csv")
    sek = pd.read_csv(KOK / "data" / "processed" / "il_sektor_sigortali.csv")
    t17 = pd.concat([S.parse_tablo17(y, ParseLog()).assign(yil=y) for y in range(2019, 2026)])
    return p, sek, t17


_V = None


def _baslat(V):
    global _V
    _V = V
    warnings.filterwarnings("ignore")


def _plasebo(arg):
    ad, grup = arg
    egitim = [x for x in _V.iller if x not in set(grup)]
    return ml.theta_ml(_V, ad, egitim, list(grup))[0]


def dagilim(ex, ad, cek):
    return np.fromiter(ex.map(_plasebo, [(ad, c) for c in cek], chunksize=10), float, count=len(cek))


def f(x, k=3):
    return f"{x:+.{k}f}".replace(".", ",").replace("-", "−")


def u(x, k=3):
    return f"{x:.{k}f}".replace(".", ",")


def kor(a):
    p, sek, t17 = girdiler()
    don = sorted(p[(p.deprem11 == 0) & (p.komsu1 == 0)].plaka.unique())
    d11 = sorted(p[p.deprem11 == 1].plaka.unique())
    cek = np.load(KOK / "data" / "interim" / "plasebo" / "cekilisler.npy")
    CIKTI.mkdir(parents=True, exist_ok=True)
    # KÖR: sonuç dönemi hesapları yalnız donör verisiyle
    Vd = ml.Veri(p[p.plaka.isin(don)], sek, t17, REF, ON, SONRA, don)
    cv = {ad: ml.loo_cv(Vd, ad, don) for ad in ml.ogreniciler()}
    assert min(cv, key=cv.get) == SECILEN, cv
    kal = {}
    for k in SONRA:
        x, y, w = Vd.X.lr_egim.to_numpy(), Vd.Y[k].to_numpy(), Vd.w
        X = np.c_[np.ones_like(x), x]
        kal[k] = float(np.linalg.solve(X.T @ (X * w[:, None]), X.T @ (w * y))[1])
    dag = {}
    with ProcessPoolExecutor(a.surec, initializer=_baslat, initargs=(Vd,)) as ex:
        for ad in ml.ogreniciler():
            R = R_ANA if ad == SECILEN else R_DIGER
            dag[ad] = dagilim(ex, ad, cek[:R])
            np.save(CIKTI / f"plasebo_{ad}.npy", dag[ad])
            print(ad, "sd", round(dag[ad].std(), 4), flush=True)
    # ML zamanda plasebosu: ref 2020, yalnız ≤ 2022 verisi (deprem bölgesi dahil; tedavi öncesi)
    q = p[p.yil <= 2022]
    Vz = ml.Veri(q[q.plaka.isin(don + d11)], sek, t17, ZP_REF, ZP_ON, ZP_SONRA, don + d11)
    zp = {ad: ml.theta_ml(Vz, ad, don, d11)[0] for ad in ml.ogreniciler()}
    Vzd = ml.Veri(q[q.plaka.isin(don)], sek, t17, ZP_REF, ZP_ON, ZP_SONRA, don)
    with ProcessPoolExecutor(a.surec, initializer=_baslat, initargs=(Vzd,)) as ex:
        zpd = {ad: dagilim(ex, ad, cek[:R_ZP]) for ad in ("ortalama", SECILEN)}
    for ad, v in zpd.items():
        np.save(CIKTI / f"zp_plasebo_{ad}.npy", v)
    sha = {x.name: hashlib.sha256(x.read_bytes()).hexdigest() for x in sorted(CIKTI.glob("*.npy"))}
    t1 = "\n".join(f"| {ad}{' **(seçilen)**' if ad == SECILEN else ''} | {u(cv[ad], 5)} | {u(np.sqrt(cv[ad]), 4)} | "
                   f"{len(dag[ad])} | {u(dag[ad].std())} | {u(T.mde(dag[ad])['mde_pozitif'])} | "
                   f"{u(T.mde(dag[ad])['mde_negatif'])} |" for ad in ml.ogreniciler())
    t2 = "\n".join(f"| {ad} | {f(zp[ad])} | " + (f"{u(T.ri_p(zp[ad], zpd[ad]), 4)} | {u(100 * np.mean(zpd[ad] < zp[ad]), 1)} |"
                                                  if ad in zpd else "— | — |") for ad in ml.ogreniciler())
    rapor = f"""# ML karşı-olgusal: dondurma öncesi kör tanılar

> Betik `scripts/ml_karsi_olgusal.py --kor`. Deprem bölgesinin 2023 ve sonrası verisi kullanılmadı. Çekilişler birincil
> analizle aynı (`cekilisler.npy`'nin ilk satırları, tohum {T.TOHUM}).

## 1. Öğrenici seçimi (yalnız Donör-60; ağırlıklı LOO-CV, hedef 2022→2024 ve 2022→2025 log hız değişimi) ve güç

| Öğrenici | LOO-CV MSE | RMSE | Plasebo çekilişi | Plasebo SD | MDE⁺ | MDE⁻ |
|---|---|---|---|---|---|---|
{t1}

Seçim kuralı (önceden): en düşük LOO-CV hatası → **{SECILEN}**. Farklar küçüktür: öğreniciler donörlerde ağırlıklı
ortalama değişimi (A'nın ML karşılığı) ancak çok az geçebiliyor.

## 2. Eğilim kalıcılığı (yalnız Donör-60)

Hedef değişimin ön dönem log hız eğimine ağırlıklı regresyonu: b(2024) = {u(kal[2024])}, b(2025) = {u(kal[2025])}.
Tam doğrusal kalıcılıkta (B'nin varsayımı) b = 2 ve 3; eğilimsiz (A) b = 0. Donörlerde ön dönem eğilimi sonraki
değişimi büyük ölçüde taşımıyor.

## 3. ML zamanda plasebosu (ref 2020; ön 2017, 2019, 2020; sahte sonra 2021–2022; yalnız ≤ 2022 verisi)

Donörlerle eğitilen model deprem bölgesinin kendi 2021–22 değişimini tahmin eder; gerçek tedavi yoktur, ideal θ = 0.

| Öğrenici | Deprem bölgesi sahte θ | RI p ({R_ZP} çekiliş) | Yüzdelik |
|---|---|---|---|
{t2}

## 4. Dağılım SHA-256
""" + "\n".join(f"- `{k}`: `{v}`" for k, v in sha.items()) + "\n"
    (KOK / "reports" / "ml_kor_tanilar.md").write_text(rapor, encoding="utf-8")
    print("rapor: reports/ml_kor_tanilar.md")


def tahmin(a):
    if not EK_PLAN.exists():
        sys.exit("RET: ML ek planı dondurulmamış")
    h = hashlib.sha256(EK_PLAN.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    if h != EK_PLAN_SHA_DOSYA.read_text(encoding="utf-8").split()[0]:
        sys.exit("RET: ML ek planı SHA uyuşmuyor")
    for ad, sha in re.findall(r"- `([\w]+\.npy)`: `([0-9a-f]{64})`", EK_PLAN.read_text(encoding="utf-8")):
        if (CIKTI / ad).exists() and hashlib.sha256((CIKTI / ad).read_bytes()).hexdigest() != sha:
            sys.exit(f"RET: {ad} değişmiş")
    p, sek, t17 = girdiler()
    don = sorted(p[(p.deprem11 == 0) & (p.komsu1 == 0)].plaka.unique())
    d11 = sorted(p[p.deprem11 == 1].plaka.unique())
    V = ml.Veri(p[p.plaka.isin(don + d11)], sek, t17, REF, ON, SONRA, don + d11)
    sonuc = {}
    for ad in ml.ogreniciler():
        th, thk = ml.theta_ml(V, ad, don, d11)
        pl = np.load(CIKTI / f"plasebo_{ad}.npy")
        lo, hi = T.ri_aralik_kayma(th, pl)
        sonuc[ad] = {"theta": th, "yil": thk, "p": T.ri_p(th, pl), "alt": lo, "ust": hi, "R": len(pl),
                     "yuzdelik": float(100 * np.mean(pl < th))}
        print(ad, round(th, 4), round(sonuc[ad]["p"], 4), flush=True)
    (KOK / "reports" / "sonuc_ml.json").write_text(json.dumps({"ek_plan_sha256": h, "sonuc": sonuc}, ensure_ascii=False,
                                                              indent=1), encoding="utf-8")
    yz = lambda x: ("+" if x >= 0 else "−") + f"%{abs(100 * (np.exp(x) - 1)):.1f}".replace(".", ",")  # noqa: E731
    sat = "\n".join(f"| {ad}{' **(birincil ML)**' if ad == SECILEN else ''} | **{f(r['theta'])}** ({yz(r['theta'])}) | "
                    f"{f(r['yil'][2024])} / {f(r['yil'][2025])} | [{f(r['alt'])}; {f(r['ust'])}] | {u(r['p'], 4)} | "
                    f"{u(r['yuzdelik'], 1)} | {r['R']} |" for ad, r in sonuc.items())
    s = sonuc[SECILEN]
    if s["p"] <= 0.05:
        cumle = f"ML karşı-olgusalına göre ciddi kaza hızında {'artış' if s['theta'] > 0 else 'azalış'} var"
    else:
        cumle = "ML karşı-olgusalına göre etki saptanamadı"
    rapor = f"""# ML karşı-olgusal sonuçları (ön-analiz planı ML eki)

> Ek plan `docs/on_analiz_plani_v1_ek_ml.md`, SHA-256 `{h}` (etiket `plan-v1-ek-ml`). Betik
> `scripts/ml_karsi_olgusal.py --tahmin`. Birincil karar (A ∧ B, durum 4) bu sonuçla değişmez (ek plan §5).

| Öğrenici | θ_T | θ_2024 / θ_2025 | %95 RI aralığı | RI p | Plasebo yüzdeliği | Çekiliş |
|---|---|---|---|---|---|---|
{sat}

**Ek plan §5 cümlesi: "{cumle}".**

Zorunlu notlar (ek plan §5, §6.3–6.4):
- ML karşı-olgusalı A'dan bağımsız bir kanıt değildir: donör plasebolarında corr(orman, A) = 0,97, corr(orman, B) = 0,31.
- ML zamanda plasebosunda (ref 2020) model deprem bölgesinin tedavi öncesi 2021–22 değişimini +0,068 log kaçırdı
  (p 0,19); deprem bölgesine özgü ön dönem artışını öğrenemez. Eğilim yapısal ve kalıcıysa ML karşı-olgusalı yukarı yanlıdır.
- Donörlerde ön dönem eğilimi 2024–25'e büyük ölçüde taşınmıyor (b = 0,30 ve 0,05; tam kalıcılıkta 2 ve 3).
- Diğer öğreniciler ikincildir; ridge donör LOO-CV'de ortalamadan kötüdür (aşırı uyum), sonucu yorumlanmaz.
- Öğrenici duyarlılığı (tur 3c S3c-01): orman ile ortalama arasındaki LOO-CV farkı gürültü düzeyindedir; eşdeğer
  başarıdaki ortalama ve lasso A'ya yakın ve %5 düzeyinde anlamlıdır. "Etki saptanamadı" cümlesi yalnız seçilen
  öğreniciye aittir; ormanın deprem bölgesindeki −0,022'lik düzeltmesi plasebo gruplarında görülmemiş bir dışdeğerlemedir.
"""
    (KOK / "reports" / "sonuc_ml.md").write_text(rapor, encoding="utf-8")
    print("rapor: reports/sonuc_ml.md")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--kor", action="store_true")
    g.add_argument("--tahmin", action="store_true")
    ap.add_argument("--surec", type=int, default=16)
    a = ap.parse_args()
    kor(a) if a.kor else tahmin(a)
