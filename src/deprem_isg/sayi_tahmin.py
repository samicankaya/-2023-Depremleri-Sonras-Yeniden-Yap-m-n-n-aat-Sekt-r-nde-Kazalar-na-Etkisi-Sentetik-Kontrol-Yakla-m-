"""İl bazında ciddi iş kazası SAYISI tahmini için ortak parçalar.

`scripts/tahmin_2027.py` (2026–2027 tahmini) ve `scripts/deprem_olmasaydi.py` (depremsiz karşı-olgusal tahmin)
bu modülü kullanır. Nedensel ön-analiz planının parçası değildir.

- Hedef: h yıl sonraki ciddi kaza sayısının bugüne log oranı, z = log((y[t+h]+1)/(y[t]+1)).
- 2018 ciddi kaza sayısı kayıt kırılımı nedeniyle kullanılmaz (hedef de özellik de olamaz).
- İki tasarım: 'dogrudan' (model z'yi öğrenir) ve 'goreli' (model ilin ulusal toplama göre ayrışmasını öğrenir;
  ulusal bileşen ayrıca verilir).
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.linear_model import RidgeCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

TOHUM = 20230206

# Sızıntı denetimi (2026-12-30): iki özellik çıkarıldı.
# - kura_x_sonra: kura konutu sayısı 2026'da açıklanan bir veridir; 2023–2024 başlangıçlı testlerde gelecek bilgisi olur.
# - deprem_bolgesi (sabit grup göstergesi): 11 ilin grubu 2023 depremiyle belirlendi; 2023 öncesi başlangıçlarda
#   sonradan bilinen bir gruplamadır. Deprem bilgisi yalnız deprem sonrası yıllarda (deprem_x_sonra) girer.
# hasar_x_sonra kalır: ağır hasar sayısı 2023 tarihlidir ve yalnız t ≥ 2023'te sıfırdan farklıdır.
OZ = ["log_y", "buyume_y", "log_kaza", "buyume_kaza", "ciddi_payi", "log_sig", "buyume_sig",
      "insaat_payi", "insaat_payi_d", "ruhsat_1000", "log_ruhsat_d", "iskan_1000", "olum_100k",
      "deprem_x_sonra", "hasar_x_sonra"]


def ozellikler(panel):
    """Panelden t yılında bilinen özellikleri üretir.

    >>> import pandas as pd
    >>> d = pd.DataFrame({"plaka": [1, 1], "yil": [2017, 2018], "kaza_g5p": [10, 5], "kaza": [20, 20],
    ...     "deprem11": 0, "sigortali": 100, "insaat_payi": 10.0, "ruhsat_daire_1000": 1.0, "ruhsat_daire": 5,
    ...     "iskan_daire": 5, "nufus": 1000, "olum_100k": 1.0, "hasar_agir_1000": None, "kura_konut_1000": None})
    >>> ozellikler(d)["y"].isna().tolist()
    [False, True]
    """
    p = panel.sort_values(["plaka", "yil"]).copy()
    p["y"] = p["kaza_g5p"].where(p["yil"] != 2018)          # 2018 kırık → NaN
    p["deprem_bolgesi"] = p["deprem11"]
    g = p.groupby("plaka")
    p["log_y"] = np.log1p(p["y"])
    p["buyume_y"] = p["log_y"] - g["log_y"].shift(1)        # t−1 → t (2018 içeren çiftler NaN)
    p["log_kaza"] = np.log1p(p["kaza"])
    p["buyume_kaza"] = p["log_kaza"] - g["log_kaza"].shift(1)
    p["ciddi_payi"] = p["y"] / p["kaza"]
    p["log_sig"] = np.log(p["sigortali"])
    p["buyume_sig"] = p["log_sig"] - g["log_sig"].shift(1)
    p["insaat_payi_d"] = p["insaat_payi"] - g["insaat_payi"].shift(1)
    p["ruhsat_1000"] = p["ruhsat_daire_1000"]
    p["log_ruhsat_d"] = np.log1p(p["ruhsat_daire"]) - g["ruhsat_daire"].shift(1).pipe(np.log1p)
    p["iskan_1000"] = p["iskan_daire"] / p["nufus"] * 1000
    p["sonra"] = (p["yil"] >= 2023).astype(int)
    p["deprem_x_sonra"] = p["deprem_bolgesi"] * p["sonra"]
    p["hasar_x_sonra"] = p["hasar_agir_1000"].fillna(0) * p["sonra"]
    p["kura_x_sonra"] = p["kura_konut_1000"].fillna(0) * p["sonra"]
    return p


def satirlar(p, h, ulusal_iller=None):
    """Her (il, t) için t'deki özellikler ve t+h hedefi.

    ulusal_iller: ulusal bileşenin hesaplandığı plaka listesi (None = bütün iller).
    """
    d = p[["plaka", "il", "yil", "y", "deprem_bolgesi"] + OZ].copy()   # deprem_bolgesi: yalnız etiket, özellik değil
    hedef = p[["plaka", "yil", "y"]].rename(columns={"y": "y_hedef"})
    hedef["yil"] = hedef["yil"] - h
    d = d.merge(hedef, on=["plaka", "yil"], how="left")
    d["hedef_yil"] = d["yil"] + h
    d["z"] = np.log1p(d["y_hedef"]) - np.log1p(d["y"])
    d["ulusal"] = d["yil"].map(ulusal_degisim(d, ulusal_iller))
    d["z_goreli"] = d["z"] - d["ulusal"]      # ilin ulusal toplama göre ayrışması
    return d


def ulusal_degisim(d, iller=None):
    """Başlangıç yılına göre seçilen illerin toplam sayısının log değişimi (iki yılı da olan iller üzerinden)."""
    tam = d[d["y"].notna() & d["y_hedef"].notna()]
    if iller is not None:
        tam = tam[tam["plaka"].isin(iller)]
    return np.log(tam.groupby("yil")["y_hedef"].sum() / tam.groupby("yil")["y"].sum())


class Sabit:
    """Kıyas: z = 0 (son yılın sayısı aynen sürer)."""
    def fit(self, X, z, w): return self
    def predict(self, X): return np.zeros(len(X))


class UlusalEgilim:
    """Kıyas: eğitim yıllarındaki ağırlıklı ortalama değişim bütün illere uygulanır."""
    def fit(self, X, z, w): self.m = np.average(z, weights=w); return self
    def predict(self, X): return np.full(len(X), self.m)


class Eksik:
    """NaN'ı eğitim medyanıyla doldurup eksiklik bayrağı ekler (orman ve ridge için)."""
    def __init__(self, model): self.model = model

    def _x(self, X):
        Xf = X.fillna(self.med)
        bay = X[self.nanli].isna().astype(float).add_suffix("_eksik")
        return pd.concat([Xf, bay], axis=1).values

    def fit(self, X, z, w):
        self.med = X.median(); self.nanli = [c for c in X.columns if X[c].isna().any()] or []
        if hasattr(self.model, "steps"):
            kw = {self.model.steps[-1][0] + "__sample_weight": w}
        else:
            kw = {"sample_weight": w}
        self.model.fit(self._x(X), z, **kw); return self

    def predict(self, X):
        Xf = X.fillna(self.med)
        for c in self.nanli:
            Xf[c + "_eksik"] = X[c].isna().astype(float)
        return self.model.predict(Xf[[*X.columns, *[c + "_eksik" for c in self.nanli]]].values)


class HGB:
    def __init__(self): self.m = HistGradientBoostingRegressor(max_iter=300, learning_rate=0.05,
                                                              max_leaf_nodes=15, min_samples_leaf=10,
                                                              l2_regularization=1.0, random_state=TOHUM)
    def fit(self, X, z, w): self.m.fit(X.values, z, sample_weight=w); return self
    def predict(self, X): return self.m.predict(X.values)


MODELLER = {
    "sabit (kıyas)": lambda: Sabit(),
    "ulusal eğilim (kıyas)": lambda: UlusalEgilim(),
    "ridge": lambda: Eksik(make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-2, 3, 30)))),
    "rastgele orman": lambda: Eksik(RandomForestRegressor(n_estimators=500, min_samples_leaf=5,
                                                          max_features=0.5, random_state=TOHUM, n_jobs=-1)),
    "gradyan artırma": lambda: HGB(),
}


def egit_tahmin(ad, d, o, tasarim="goreli", ulusal_hat=0.0):
    """Başlangıç yılı o: hedef yılı ≤ o olan satırlarla eğit, o yılının özelliklerinden o+h'yi tahmin et.

    tasarim 'dogrudan': model ilin toplam değişimini öğrenir.
    tasarim 'goreli': model yalnız ilin ulusal toplama göre ayrışmasını öğrenir; tahminde ulusal bileşen olarak
    ulusal_hat eklenir (varsayılan 0 = ulusal toplam son yılın düzeyinde kalır).
    """
    hedef = "z" if tasarim == "dogrudan" else "z_goreli"
    tr = d[(d["hedef_yil"] <= o) & d[hedef].notna() & d["y"].notna()]
    te = d[(d["yil"] == o) & d["y"].notna()].copy()
    assert tr["hedef_yil"].max() <= o, "sızıntı: eğitimde başlangıç yılından sonraki hedef"
    w = np.sqrt(tr["y"].values + 1)
    m = MODELLER[ad]().fit(tr[OZ], tr[hedef].values, w)
    te["z_hat"] = m.predict(te[OZ]) + (0.0 if tasarim == "dogrudan" else ulusal_hat)
    te["y_hat"] = (te["y"] + 1) * np.exp(te["z_hat"]) - 1
    return te, m, tr


def olcutler(te):
    e = te["y_hat"] - te["y_hedef"]
    return {"MAE": float(e.abs().mean()), "RMSE": float(np.sqrt((e ** 2).mean())),
            "WAPE": float(e.abs().sum() / te["y_hedef"].sum()),
            "toplam_hata": float(te["y_hat"].sum() / te["y_hedef"].sum() - 1)}
