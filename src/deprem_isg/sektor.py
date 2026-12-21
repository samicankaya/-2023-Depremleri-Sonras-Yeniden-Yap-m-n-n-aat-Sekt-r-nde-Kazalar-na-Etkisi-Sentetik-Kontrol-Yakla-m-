"""θ_W (sektör içi risk) için sektör verisi — tur 1 hakem eylemi H-06, tur 2 veri hattı denetimi A-01.

Üretilen iki tablo:
- ulusal sektör grubu × yıl: kaza, ciddi kaza (5+ gün), ölüm (Bölüm 3, Tablo 3.1.1 / 3.1.2 (4a), NACE bölüm
  alt toplam satırları) ve zorunlu sigortalı (Bölüm 1, Tablo 1.11 genel toplam sütunu, bölümlerin toplamı);
- il × sektör grubu × yıl zorunlu sigortalı (Tablo 1.11).

Kompozisyon standardize beklenen sayı: E_std_it = Σ_s S_its · λ_st, λ_st = ulusal sonuç_st / ulusal sigortalı_st.

Sınıflama: Bölüm 3 kaza tabloları 2024'ten, Tablo 1.11 2025'ten itibaren NACE Rev.2.1'dir. Sektör grupları iki
sürümde de aynı bölüm kodlarıyla tanımlıdır (45'in kalkması "diğer" içinde kalır). Rev.2.1'de 41.10 (inşaat
projelerinin geliştirilmesi) 68.12'ye taşındı; bunun inşaat sigortalısının yaklaşık %0,9'u olduğu tur 1'de ölçüldü.
2016 Tablo 1.11 stajyer/kursiyer içerdiği için (H-01) bu modül 2017–2025'i üretir.
"""

from __future__ import annotations

import re

import openpyxl
import pandas as pd

from .sgk import (PAT_SIGORTALI, PAT_ULUSAL_KAZA, PAT_ULUSAL_OLUM, ParseLog, _assert_header, _num, find_sheet,
                  norm, plaka_of, yearbook_file)

YILLAR = tuple(range(2017, 2026))

GRUPLAR = {
    "madencilik": range(5, 10),     # 05–09
    "imalat": range(10, 34),        # 10–33
    "insaat": range(41, 44),        # 41–43
    "ulastirma": range(49, 54),     # 49–53
}
GRUP_SIRASI = ("madencilik", "imalat", "insaat", "ulastirma", "diger")


def grup_of(bolum: int) -> str:
    for g, r in GRUPLAR.items():
        if bolum in r:
            return g
    return "diger"


_BOLUM = re.compile(r"\s*(\d{2})\s*-")


def _bolum_alt_toplamlari(rows, h: int):
    """NACE bölüm alt toplam satırları: A sütunu '41-…', B ve C boş. {bolum: satır}."""
    out = {}
    for r in rows[h:]:
        if not r or not isinstance(r[0], str):
            continue
        m = _BOLUM.match(r[0])
        if m and r[1] is None and r[2] is None:
            b = int(m.group(1))
            if b in out:
                raise ValueError(f"bölüm {b} iki alt toplam satırı")
            out[b] = r
    return out


def _kodsuz_ve_toplam(rows, h: int):
    """Bölüm koduyla başlamayan veri satırları (ör. 'Bilinmeyen') ve tek 'Toplam' satırı."""
    toplam, kodsuz = None, []
    for r in rows[h + 1:]:
        if not r or not isinstance(r[0], str) or _BOLUM.match(r[0]):
            continue
        if not any(isinstance(c, (int, float)) for c in r[3:]):
            continue
        if norm(r[0]).startswith("toplam"):
            if toplam is not None:
                raise LookupError("iki Toplam satırı")
            toplam = r
        else:
            kodsuz.append(r)
    if toplam is None:
        raise LookupError("Toplam satırı yok")
    return kodsuz, toplam


def parse_ulusal_sektor(wb, yil: int, log: ParseLog) -> pd.DataFrame:
    """Ulusal NACE bölümü × (kaza, kaza_g5p, olum)."""
    kayit = {}
    # kaza: 5+ = Erkek '5+' (sütun 9) + Kadın '5+' (sütun 15); toplam kaza sütun 18 ('Toplam' altında Toplam)
    sheet, rows = find_sheet(wb, PAT_ULUSAL_KAZA, yil)
    h = next(i for i, r in enumerate(rows[:15]) if r and isinstance(r[0], str) and norm(r[0]).startswith("ekonomik"))
    _assert_header(rows, h, {(1, 3): "Erkek", (1, 9): "Kadın", (1, 15): "Toplam", (2, 8): "5+", (2, 14): "5+",
                             (2, 17): "Toplam"}, yil, sheet)
    bol = _bolum_alt_toplamlari(rows, h)
    kodsuz, top = _kodsuz_ve_toplam(rows, h)
    for b, r in bol.items():
        ctx = f"{yil} {sheet} bölüm {b}"
        kayit[b] = {"kaza": _num(r[17], ctx, [0]), "kaza_g5p": _num(r[8], ctx, [0]) + _num(r[14], ctx, [0])}
    for ad, f in (("kaza", lambda r: _num(r[17], "", [0])), ("kaza_g5p", lambda r: _num(r[8], "", [0]) + _num(r[14], "", [0]))):
        s = sum(v[ad] for v in kayit.values())
        x = sum(f(r) for r in kodsuz)
        t = f(top)
        log.add(yil, sheet, f"Σ NACE bölüm alt toplamı + kodsuz = Toplam [{ad}]", s + x == t,
                f"Σbölüm={s} + kodsuz={x} ({'; '.join(str(r[0])[:30] for r in kodsuz)}) ; toplam={t}")
    log.info(yil, sheet, "NACE bölüm sayısı (kaza tablosu)", str(len(bol)))
    # ölüm: iş kazası sonucu ölüm, Toplam sütun 6
    sheet, rows = find_sheet(wb, PAT_ULUSAL_OLUM, yil)
    h = next(i for i, r in enumerate(rows[:15]) if r and isinstance(r[0], str) and norm(r[0]).startswith("ekonomik"))
    _assert_header(rows, h, {(0, 3): "İş kazası", (2, 3): "Erkek", (2, 5): "Toplam"}, yil, sheet)
    bol2 = _bolum_alt_toplamlari(rows, h)
    kodsuz, top = _kodsuz_ve_toplam(rows, h)
    if set(bol2) != set(bol):
        raise ValueError(f"{yil}: kaza ve ölüm tablolarının bölüm kümeleri farklı")
    for b, r in bol2.items():
        kayit[b]["olum"] = _num(r[5], f"{yil} {sheet} bölüm {b}", [0])
    s = sum(v["olum"] for v in kayit.values())
    x = sum(_num(r[5], "", [0]) for r in kodsuz)
    t = _num(top[5], "", [0])
    log.add(yil, sheet, "Σ NACE bölüm alt toplamı + kodsuz = Toplam [olum]", s + x == t,
            f"Σbölüm={s} + kodsuz={x} ; toplam={t}")
    df = pd.DataFrame([{"yil": yil, "bolum": b, **v} for b, v in sorted(kayit.items())])
    return df


def parse_il_sektor_sigortali(wb, yil: int, log: ParseLog) -> pd.DataFrame:
    """Tablo 1.11: il × NACE bölümü zorunlu sigortalı (uzun biçim) + ulusal (genel toplam sütunu)."""
    sheet, rows = find_sheet(wb, PAT_SIGORTALI, yil)
    hdr = next(i for i, r in enumerate(rows[:12]) if any(isinstance(c, str) and c.strip() == "Adana" for c in r))
    pos, genel = {}, None
    for j, c in enumerate(rows[hdr]):
        if not isinstance(c, str) or j < 2:
            continue
        p = plaka_of(c)
        if p is not None:
            pos[p] = j
        elif "genel" in norm(c):
            genel = j
    if len(pos) != 81 or genel is None:
        raise ValueError(f"{yil} {sheet}: {len(pos)} il sütunu")
    recs = []
    for r in rows[hdr + 2:]:
        if not r or r[0] is None or not re.fullmatch(r"\d{1,2}", str(r[0]).strip()):
            continue
        b = int(str(r[0]).strip())
        for p, j in pos.items():
            recs.append({"yil": yil, "plaka": p, "bolum": b, "sigortali": _num(r[j + 1], f"{yil} {sheet} {p} {b}", [0])})
        recs.append({"yil": yil, "plaka": 0, "bolum": b, "sigortali": _num(r[genel + 1], f"{yil} genel {b}", [0])})
    df = pd.DataFrame(recs)
    il = df[df.plaka > 0].groupby("bolum").sigortali.sum()
    gn = df[df.plaka == 0].set_index("bolum").sigortali
    log.add(yil, sheet, "Σ il = Genel toplam, her NACE bölümünde [sigortali]", bool((il == gn).all()),
            f"{int((il != gn).sum())} bölümde fark")
    log.info(yil, sheet, "NACE bölüm sayısı (Tablo 1.11)", str(df.bolum.nunique()))
    return df


def build_sektor(years=YILLAR, log: ParseLog | None = None):
    """(ulusal_grup, il_grup) DataFrame'leri. ulusal_grup: yil × grup sayımlar, sigortalı ve λ hızları."""
    log = log or ParseLog()
    ul, il = [], []
    for y in years:
        wb3 = openpyxl.load_workbook(yearbook_file(y, "3"), read_only=True, data_only=True)
        wb1 = openpyxl.load_workbook(yearbook_file(y, "1"), read_only=True, data_only=True)
        try:
            ul.append(parse_ulusal_sektor(wb3, y, log))
            il.append(parse_il_sektor_sigortali(wb1, y, log))
        finally:
            wb3.close()
            wb1.close()
    ul = pd.concat(ul, ignore_index=True)
    il = pd.concat(il, ignore_index=True)
    ul["grup"] = ul.bolum.map(grup_of)
    il["grup"] = il.bolum.map(grup_of)
    ilg = il[il.plaka > 0].groupby(["plaka", "yil", "grup"], as_index=False).sigortali.sum()
    ulus_sig = il[il.plaka > 0].groupby(["yil", "grup"]).sigortali.sum().rename("sigortali")
    ulg = ul.groupby(["yil", "grup"])[["kaza", "kaza_g5p", "olum"]].sum().join(ulus_sig).reset_index()
    for c in ("kaza", "kaza_g5p", "olum"):
        ulg[f"lam_{c}"] = ulg[c] / ulg["sigortali"]
    return ulg, ilg, log


def beklenen_std(ulg: pd.DataFrame, ilg: pd.DataFrame) -> pd.DataFrame:
    """İl × yıl kompozisyon standardize beklenen sayılar: E_<sonuç>_std = Σ_s S_its · λ_st."""
    m = ilg.merge(ulg[["yil", "grup", "lam_kaza", "lam_kaza_g5p", "lam_olum"]], on=["yil", "grup"], validate="many_to_one")
    out = pd.DataFrame({"plaka": m.plaka, "yil": m.yil})
    for c in ("kaza", "kaza_g5p", "olum"):
        out[f"E_{c}_std"] = m.sigortali * m[f"lam_{c}"]
    return out.groupby(["plaka", "yil"], as_index=False).sum()


# --------------------------------------------------------------------------- Tablo 1.7 (H-07 / A-02)
PAT_T17 = r"aktif sigortalilarin il ve sigortalilik turune gore"
T17_SPEC = {(0, 2): "aktif", (1, 2): "Toplam aktif", (1, 3): "Zorunlu", (1, 6): "Stajyer", (1, 7): "Çırak",
            (2, 4): "Uzun vade", (2, 5): "Ek-9"}


def parse_tablo17(yil: int, log: ParseLog) -> pd.DataFrame:
    """Tablo 1.7: il × 4/1-a aktif sigortalı türü (2019+): zorunlu (II+III), stajyer-kursiyer (IV), çırak (V)."""
    from .sgk import _il_and_total_rows, _header_row
    wb = openpyxl.load_workbook(yearbook_file(yil, "1"), read_only=True, data_only=True)
    try:
        sheet, rows = find_sheet(wb, PAT_T17, yil)
    finally:
        wb.close()
    h = _header_row(rows, yil, sheet)
    _assert_header(rows, h, T17_SPEC, yil, sheet)
    il_rows, total, extra = _il_and_total_rows(rows, h + 1, yil, sheet)
    recs = []
    for p, r in il_rows.items():
        ctx = f"{yil} {sheet} {p}"
        z, ii, iii = (_num(r[j], ctx, [0]) for j in (3, 4, 5))
        if z != ii + iii:
            raise AssertionError(f"{ctx}: zorunlu {z} ≠ II+III {ii + iii}")
        recs.append({"plaka": p, "yil": yil, "t17_zorunlu": z, "t17_stajyer": _num(r[6], ctx, [0]),
                     "t17_cirak": _num(r[7], ctx, [0])})
    df = pd.DataFrame(recs)
    for c, j in (("t17_zorunlu", 3), ("t17_stajyer", 6), ("t17_cirak", 7)):
        t = _num(total[j], f"{yil} toplam", [0])
        x = sum(_num(r[j], "", [0]) for _, r in extra)
        log.add(yil, sheet, f"Σ il + ile atanmamış = Toplam [{c}]", int(df[c].sum()) + x == t,
                f"Σil={int(df[c].sum())} + {x} ; toplam={t}")
    return df
