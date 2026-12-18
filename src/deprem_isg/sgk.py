"""SGK İstatistik Yıllığı (2016–2025) Excel ayrıştırıcıları.

Tasarım ilkeleri
----------------
1. Tablo numarası yıla göre değiştiği için (ör. il×kaza tablosu 2016'da 3.2, 2017'de 3.1.5,
   2018+ 3.1.4) sayfalar **başlık metnine göre** bulunur; tam olarak bir eşleşme zorunludur.
2. Sütunlar sabit indeksle okunur; ancak her okumadan önce başlık hücrelerindeki etiketler
   doğrulanır (`_assert_label`). Düzen değişirse ayrıştırıcı sessizce yanlış veri üretmez, hata verir.
3. Her il satırında iç tutarlılık (Erkek+Kadın=Toplam, alt kırılımlar toplamı) ve tablo
   düzeyinde il toplamı = "Toplam" satırı kontrol edilir. Sonuçlar `ParseLog`a yazılır.
4. Boş hücre (None) 0 kabul edilir ama sayılır ve raporlanır; sayıya çevrilemeyen metin hata verir.

Kapsam: 5510 s.K. 4/1-a sigortalıları (hizmet akdiyle çalışanlar).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import openpyxl
import pandas as pd

from .iller import _TR, load_iller, norm, plaka_of
from .paths import RAW

WS = re.compile(r"\s+")


# --------------------------------------------------------------------------- yardımcılar
@dataclass
class ParseLog:
    """Ayrıştırma sırasında üretilen kontrol kayıtları (rapora gider)."""

    records: list[dict] = field(default_factory=list)

    def add(self, yil: int, tablo: str, kontrol: str, sonuc: bool, detay: str = "") -> None:
        self.records.append({"yil": yil, "tablo": tablo, "kontrol": kontrol,
                             "sonuc": "GEÇTİ" if sonuc else "KALDI", "detay": detay})

    def frame(self) -> pd.DataFrame:
        return pd.DataFrame(self.records, columns=["yil", "tablo", "kontrol", "sonuc", "detay"])


def _clean(x: object) -> str:
    return WS.sub(" ", str(x)).strip() if x is not None else ""


def _num(x: object, ctx: str, none_counter: list[int]) -> int:
    """Hücreyi tamsayıya çevirir. None -> 0 (sayılır); '-' -> 0; diğer metin -> hata."""
    if x is None:
        none_counter[0] += 1
        return 0
    if isinstance(x, (int, float)):
        if float(x) != int(x):
            raise ValueError(f"{ctx}: tamsayı olmayan değer {x!r}")
        return int(x)
    s = str(x).strip()
    if s in ("", "-", "–"):
        none_counter[0] += 1
        return 0
    if s.startswith("="):
        raise ValueError(f"{ctx}: formül hücresinin önbellek değeri yok ({s[:30]})")
    try:
        return int(float(s.replace(".", "").replace(",", ".")))
    except ValueError as e:
        raise ValueError(f"{ctx}: sayıya çevrilemedi {x!r}") from e


def yearbook_file(yil: int, bolum: str) -> Path:
    """Yıla ait yıllık dosyası. bolum: '1' (sigortalı/işyeri) veya '3' (iş kazası, 4/a)."""
    d = RAW / str(yil)
    files = sorted(d.glob("*.xlsx"))
    if bolum == "1":
        cand = [f for f in files if re.search(r"B.L.M 1\b", f.name)]
    elif bolum == "3":
        cand = [f for f in files
                if re.search(r"B.L.M 3(-1| İş)", f.name) and not re.search(r"4b|3-\s?2", f.name)]
    else:
        raise ValueError(bolum)
    if len(cand) != 1:
        raise FileNotFoundError(f"{yil} Bölüm {bolum}: {len(cand)} aday dosya: {[c.name for c in cand]}")
    return cand[0]


def _sheet_title(ws, max_row: int = 10) -> str:
    for r in ws.iter_rows(max_row=max_row, values_only=True):
        for c in r:
            if isinstance(c, str) and re.match(r"\s*tablo", c, re.I):
                return _clean(c)
    return ""


def fold(s: str) -> str:
    """Türkçe metni ASCII küçük harfe katlar (boşluklar korunur). re.I Türkçe 'İ'yi güvenilir
    katlamadığı için başlık eşleştirmesi bu katlanmış metin üzerinde ASCII regex ile yapılır."""
    s = s.replace("İ", "i").replace("I", "ı").lower().translate(_TR)
    return WS.sub(" ", s).strip()


def find_sheet(wb, pattern: str, yil: int) -> tuple[str, list[tuple]]:
    """Katlanmış başlığı ASCII regex ile eşleşen TEK sayfayı bulur; (sayfa_adı, satırlar)."""
    rx = re.compile(pattern)
    hits = []
    for name in wb.sheetnames:
        ws = wb[name]
        if rx.search(fold(_sheet_title(ws))):
            hits.append(name)
    if len(hits) != 1:
        raise LookupError(f"{yil}: '{pattern}' için {len(hits)} sayfa eşleşti: {hits}")
    rows = list(wb[hits[0]].iter_rows(values_only=True))
    return hits[0], rows


def _header_row(rows: list[tuple], yil: int, sheet: str) -> int:
    for i, r in enumerate(rows[:15]):
        if r and r[0] is not None and norm(r[0]).startswith("ilkod"):
            return i
    raise LookupError(f"{yil} {sheet}: 'İl kodları' başlık satırı bulunamadı")


def _cell(rows, i, j) -> str:
    try:
        return _clean(rows[i][j])
    except IndexError:
        return ""


def _assert_label(rows, i, j, expect: str, yil: int, sheet: str) -> None:
    got = _cell(rows, i, j)
    if expect.lower() not in got.lower():
        raise AssertionError(f"{yil} {sheet}: satır {i+1} sütun {j+1} '{expect}' bekleniyordu, '{got[:40]}' bulundu")


_NOTE = re.compile(r"\s*(\(\d|\(\*|\*|not\b|note\b|kaynak|source)", re.I)


def _il_and_total_rows(rows, start: int, yil: int, sheet: str):
    """Başlıktan sonraki satırları üçe ayırır.

    il_rows : plaka -> satır (tam 81 il zorunlu)
    total   : "Toplam" satırı
    extra   : ile atanmamış ama sayısal değer taşıyan satırlar (ör. "Bilinmeyen",
              "Sigortalılığı sona erdikten sonra meslek hastalığı teşhisi konulan").
              Etiket A veya B sütununda olabilir. Dipnotlar hariç tutulur.
    """
    il_rows: dict[int, tuple] = {}
    total = None
    extra: list[tuple[str, tuple]] = []
    for r in rows[start:]:
        if not r or len(r) < 3:
            continue
        label = next((c for c in (r[1], r[0]) if isinstance(c, str) and c.strip()), None)
        if label is None:
            continue
        p = plaka_of(label)
        if p is not None:
            if p in il_rows:
                raise ValueError(f"{yil} {sheet}: {label} iki kez geçiyor")
            il_rows[p] = r
        elif norm(label).startswith("toplam"):
            if total is not None:
                raise ValueError(f"{yil} {sheet}: birden fazla Toplam satırı")
            total = r
        elif not _NOTE.match(label) and any(isinstance(c, (int, float)) for c in r[2:]):
            extra.append((_clean(label)[:80], r))
    if len(il_rows) != 81:
        missing = sorted(set(load_iller().plaka) - set(il_rows))
        raise ValueError(f"{yil} {sheet}: {len(il_rows)} il bulundu; eksik plakalar {missing}")
    return il_rows, total, extra


# --------------------------------------------------------------------------- tablo tanımları
# Başlık regex'leri (2016–2025 tüm yıllarda tek eşleşme verecek biçimde)
# (fold() uygulanmış başlık metni üzerinde; ASCII)
PAT_KAZA = r"is kazasi geciren (ve|veya) meslek hastaligina tutulan sigortali sayilarinin illere"
PAT_OLUM = r"sonucu olenlerin illere"
PAT_GIG = r"is kazasi gecirenlerin gecici is goremezlik.*illere"
PAT_SIG = r"yil icinde.*surekli is goremezlik geliri baglananlarin illere"
PAT_SIGORTALI = r"faaliyet gru[bp]\w* ve (illere|ile) gore"


def parse_kaza(wb, yil: int, log: ParseLog) -> pd.DataFrame:
    """İl × iş kazası ve meslek hastalığı (sigortalı sayısı).

    Sütunlar (0-indeks): 2–7 Erkek iş göremezlik süresine göre [kaza günü çalışır, kaza günü
    iş göremez, 2, 3, 4, 5+ gün]; 8–13 aynı kırılım Kadın; 14/15/16 iş kazası E/K/Toplam;
    17/18/19 meslek hastalığı E/K/Toplam.
    """
    sheet, rows = find_sheet(wb, PAT_KAZA, yil)
    h = _header_row(rows, yil, sheet)
    _assert_label(rows, h, 2, "göremezlik", yil, sheet)
    _assert_label(rows, h, 17, "Meslek", yil, sheet)
    _assert_label(rows, h + 1, 2, "Erkek", yil, sheet)
    _assert_label(rows, h + 1, 8, "Kadın", yil, sheet)
    _assert_label(rows, h + 1, 14, "Toplam", yil, sheet)
    _assert_label(rows, h + 2, 2, "çalışır", yil, sheet)
    _assert_label(rows, h + 2, 7, "5+", yil, sheet)
    _assert_label(rows, h + 2, 14, "Erkek", yil, sheet)
    _assert_label(rows, h + 2, 16, "Toplam", yil, sheet)
    _assert_label(rows, h + 2, 19, "Toplam", yil, sheet)
    il_rows, total, extra = _il_and_total_rows(rows, h + 3, yil, sheet)

    nones = [0]
    recs, bad = [], []
    for p, r in il_rows.items():
        v = [_num(r[j], f"{yil} {sheet} plaka {p} sütun {j+1}", nones) for j in range(2, 20)]
        e_br, k_br = v[0:6], v[6:12]
        kaza_e, kaza_k, kaza, mh_e, mh_k, mh = v[12:18]
        if sum(e_br) != kaza_e or sum(k_br) != kaza_k or kaza_e + kaza_k != kaza or mh_e + mh_k != mh:
            bad.append(p)
        recs.append({
            "plaka": p, "yil": yil,
            "kaza_e": kaza_e, "kaza_k": kaza_k, "kaza": kaza,
            "kaza_calisir": e_br[0] + k_br[0],          # kaza günü işe devam (iş göremezlik yok)
            "kaza_gun0": e_br[1] + k_br[1],             # yalnız kaza günü iş göremez
            "kaza_g2": e_br[2] + k_br[2], "kaza_g3": e_br[3] + k_br[3], "kaza_g4": e_br[4] + k_br[4],
            "kaza_g5p": e_br[5] + k_br[5],              # 5+ gün iş göremez (ESAW kapsamı ~ 'en az 4 gün')
            "mh": mh,
        })
    log.add(yil, sheet, "il satırı iç tutarlılık (alt kırılım=E, E+K=T)", not bad, f"tutarsız plaka: {bad}" if bad else "")
    df = pd.DataFrame(recs)
    _check_total(df, total, {"kaza_e": 14, "kaza_k": 15, "kaza": 16, "mh": 19}, yil, sheet, log, extra)
    log.add(yil, sheet, "boş hücre sayısı (0 kabul edildi)", True, str(nones[0]))
    return df


def parse_olum(wb, yil: int, log: ParseLog) -> pd.DataFrame:
    """İl × yıl içinde iş kazası / meslek hastalığı sonucu ölen sayısı.

    Sütunlar: 2/3/4 iş kazası E/K/Toplam; 5/6/7 meslek hastalığı E/K/Toplam.
    """
    sheet, rows = find_sheet(wb, PAT_OLUM, yil)
    h = _header_row(rows, yil, sheet)
    _assert_label(rows, h, 2, "İş kazası", yil, sheet)
    _assert_label(rows, h, 5, "Meslek", yil, sheet)
    sub = next(i for i in range(h, h + 4) if "erkek" in _cell(rows, i, 2).lower())
    _assert_label(rows, sub, 3, "Kadın", yil, sheet)
    _assert_label(rows, sub, 4, "Toplam", yil, sheet)
    _assert_label(rows, sub, 7, "Toplam", yil, sheet)
    il_rows, total, extra = _il_and_total_rows(rows, sub + 1, yil, sheet)
    nones, recs, bad = [0], [], []
    for p, r in il_rows.items():
        v = [_num(r[j], f"{yil} {sheet} plaka {p} sütun {j+1}", nones) for j in range(2, 8)]
        if v[0] + v[1] != v[2] or v[3] + v[4] != v[5]:
            bad.append(p)
        recs.append({"plaka": p, "yil": yil, "olum_e": v[0], "olum_k": v[1], "olum": v[2], "olum_mh": v[5]})
    log.add(yil, sheet, "il satırı iç tutarlılık (E+K=T)", not bad, f"tutarsız plaka: {bad}" if bad else "")
    df = pd.DataFrame(recs)
    _check_total(df, total, {"olum_e": 2, "olum_k": 3, "olum": 4, "olum_mh": 7}, yil, sheet, log, extra)
    log.add(yil, sheet, "boş hücre sayısı (0 kabul edildi)", True, str(nones[0]))
    return df


def parse_gig(wb, yil: int, log: ParseLog) -> pd.DataFrame:
    """İl × iş kazası kaynaklı geçici iş göremezlik süresi (gün).

    Sütunlar: 2–11 ayakta (E 2–6, K 7–11), 12–21 hastanede yatarak (E 12–16, K 17–21),
    22/23 toplam (ayakta+yatarak) E/K.
    """
    sheet, rows = find_sheet(wb, PAT_GIG, yil)
    h = _header_row(rows, yil, sheet)
    _assert_label(rows, h, 2, "Geçici", yil, sheet)
    _assert_label(rows, h, 12, "Geçici", yil, sheet)
    _assert_label(rows, h, 22, "Toplam", yil, sheet)
    _assert_label(rows, h + 2, 22, "Erkek", yil, sheet)
    _assert_label(rows, h + 2, 23, "Kadın", yil, sheet)
    il_rows, total, extra = _il_and_total_rows(rows, h + 3, yil, sheet)
    nones, recs, bad = [0], [], []
    for p, r in il_rows.items():
        v = [_num(r[j], f"{yil} {sheet} plaka {p} sütun {j+1}", nones) for j in range(2, 24)]
        ayakta_e, ayakta_k, yatarak_e, yatarak_k = sum(v[0:5]), sum(v[5:10]), sum(v[10:15]), sum(v[15:20])
        top_e, top_k = v[20], v[21]
        if ayakta_e + yatarak_e != top_e or ayakta_k + yatarak_k != top_k:
            bad.append(p)
        recs.append({"plaka": p, "yil": yil, "gig_gun": top_e + top_k,
                     "gig_gun_yatarak": yatarak_e + yatarak_k})
    log.add(yil, sheet, "il satırı iç tutarlılık (ayakta+yatarak=toplam)", not bad, f"tutarsız plaka: {bad}" if bad else "")
    df = pd.DataFrame(recs)
    if total is not None:
        tv = sum(_num(total[j], f"{yil} {sheet} Toplam", [0]) for j in (22, 23))
        x = sum(_num(r[j] if j < len(r) else None, "", [0]) for _, r in extra for j in (22, 23))
        ok = int(df.gig_gun.sum()) + x == tv
        log.add(yil, sheet, "Σ il + ile atanmamış = Toplam [gig_gun]", ok,
                f"Σil={int(df.gig_gun.sum())} + ile atanmamış={x} ; toplam={tv}")
        if x:
            log.add(yil, sheet, "ile atanmamış hacim [gig_gun]", True, f"{x} ({100*x/tv:.2f}%)")
    else:
        log.add(yil, sheet, "Toplam satırı mevcut", False, "Toplam satırı bulunamadı")
    log.add(yil, sheet, "boş hücre sayısı (0 kabul edildi)", True, str(nones[0]))
    return df


def parse_sig(wb, yil: int, log: ParseLog) -> pd.DataFrame:
    """İl × yıl içinde sürekli iş göremezlik geliri bağlanan sayısı.

    Bloklar: 2–7 o yıl geçirilen kaza/MH; 8–13 geçmiş yıllarda geçirilen; 14–19 toplam.
    Her blokta: iş kazası E/K/T, meslek hastalığı E/K/T.
    """
    sheet, rows = find_sheet(wb, PAT_SIG, yil)
    h = _header_row(rows, yil, sheet)
    _assert_label(rows, h, 2, "yılı içinde", yil, sheet)
    _assert_label(rows, h, 8, "Geçmiş", yil, sheet)
    _assert_label(rows, h, 14, "Toplam", yil, sheet)
    _assert_label(rows, h + 1, 14, "İş kazası", yil, sheet)
    _assert_label(rows, h + 2, 16, "Toplam", yil, sheet)
    il_rows, total, extra = _il_and_total_rows(rows, h + 3, yil, sheet)
    nones, recs, bad = [0], [], []
    for p, r in il_rows.items():
        v = [_num(r[j], f"{yil} {sheet} plaka {p} sütun {j+1}", nones) for j in range(2, 20)]
        ik_yil, ik_gecmis, ik_top = v[2], v[8], v[14]
        if ik_yil + ik_gecmis != ik_top or v[0] + v[1] != v[2] or v[12] + v[13] != v[14]:
            bad.append(p)
        recs.append({"plaka": p, "yil": yil, "sig_ik": ik_top, "sig_ik_ayniyil": ik_yil, "sig_mh": v[17]})
    log.add(yil, sheet, "il satırı iç tutarlılık (aynı yıl+geçmiş=toplam)", not bad, f"tutarsız plaka: {bad}" if bad else "")
    df = pd.DataFrame(recs)
    _check_total(df, total, {"sig_ik": 16, "sig_mh": 19}, yil, sheet, log, extra)
    log.add(yil, sheet, "boş hücre sayısı (0 kabul edildi)", True, str(nones[0]))
    return df


def parse_sigortali(wb, yil: int, log: ParseLog) -> pd.DataFrame:
    """İl × 4/1-a zorunlu sigortalı ve işyeri sayısı; toplam ve inşaat (NACE 41–43).

    Her il iki sütun kaplar (İşyeri, Sigortalı). 2016–2018 tablolarında araya sayfa düzeni
    nedeniyle tekrar eden 'Faaliyet kodu' sütunları girer; bu yüzden il konumları başlık
    satırındaki il adlarından bulunur.
    """
    sheet, rows = find_sheet(wb, PAT_SIGORTALI, yil)
    hdr = next(i for i, r in enumerate(rows[:12]) if any(isinstance(c, str) and c.strip() == "Adana" for c in r))
    pos: dict[int, int] = {}
    genel = None
    for j, c in enumerate(rows[hdr]):
        if not isinstance(c, str) or j < 2:
            continue
        p = plaka_of(c)
        if p is not None:
            if p in pos:
                raise ValueError(f"{yil} {sheet}: {c} iki kez")
            pos[p] = j
        elif "genel" in norm(c):
            genel = j
    if len(pos) != 81 or genel is None:
        raise ValueError(f"{yil} {sheet}: {len(pos)} il sütunu, genel toplam={genel}")
    for p, j in list(pos.items())[:3] + [(0, genel)]:
        _assert_label(rows, hdr + 1, j, "yeri", yil, sheet)
        _assert_label(rows, hdr + 1, j + 1, "Sigortalı", yil, sheet)

    def code_of(r):
        c = r[0]
        if c is None:
            return None
        s = str(c).strip()
        return s.zfill(2) if s.isdigit() else s

    # Toplam satırı: NACE kodu taşımaz ve etiketi "Toplam" ile BAŞLAR. ("in" kullanılmaz:
    # NACE Rev.2.1'de 38 "Atık toplama, ..." etiketi "toplam" içerir — 2025'te gerçek hata kaynağı.)
    totals = [r for r in rows[hdr + 2:] if r and not re.fullmatch(r"\d{2}", code_of(r) or "")
              and any(isinstance(c, str) and norm(c).startswith("toplam") for c in r[:2])]
    if len(totals) != 1:
        raise LookupError(f"{yil} {sheet}: {len(totals)} Toplam satırı adayı")
    total = totals[0]
    insaat = [r for r in rows[hdr + 2:] if r and code_of(r) in ("41", "42", "43")]
    if len(insaat) != 3:
        raise LookupError(f"{yil} {sheet}: NACE 41–43 satırı sayısı {len(insaat)}")

    nones, recs = [0], []
    for p, j in pos.items():
        ctx = f"{yil} {sheet} plaka {p}"
        recs.append({
            "plaka": p, "yil": yil,
            "isyeri": _num(total[j], ctx, nones), "sigortali": _num(total[j + 1], ctx, nones),
            "insaat_isyeri": sum(_num(r[j], ctx, nones) for r in insaat),
            "insaat_sigortali": sum(_num(r[j + 1], ctx, nones) for r in insaat),
        })
    df = pd.DataFrame(recs)
    for col, off in (("isyeri", 0), ("sigortali", 1)):
        g = _num(total[genel + off], f"{yil} genel", [0])
        log.add(yil, sheet, f"Σ il = Genel toplam [{col}]", int(df[col].sum()) == g, f"Σil={int(df[col].sum())} genel={g}")
    gi = sum(_num(r[genel + 1], f"{yil} genel", [0]) for r in insaat)
    log.add(yil, sheet, "Σ il = Genel toplam [insaat_sigortali]", int(df.insaat_sigortali.sum()) == gi,
            f"Σil={int(df.insaat_sigortali.sum())} genel={gi}")
    # Alt faaliyet satırlarının toplamı = Toplam satırı (her il için)
    code_rows = [r for r in rows[hdr + 2:] if r and code_of(r) and re.fullmatch(r"\d{2}", code_of(r) or "")]
    # NACE kodu taşımayan ama toplama giren satırlar (ör. "Ek-9 Ev Hizmetlerinde 10 Günden Fazla")
    other_rows = [r for r in rows[hdr + 2:] if r and r is not total and r not in code_rows
                  and isinstance(r[0] or r[1], str) and not _NOTE.match(str(r[0] or r[1]))
                  and any(isinstance(c, (int, float)) for c in r[2:])]
    bad = [p for p, j in pos.items()
           if sum(_num(r[j + 1], "", [0]) for r in code_rows + other_rows) != _num(total[j + 1], "", [0])]
    other_lbl = "; ".join(_clean(r[0] or r[1])[:50] for r in other_rows)
    log.add(yil, sheet, "Σ NACE-2 + kodsuz satırlar = Toplam [sigortali], il bazında", not bad,
            f"{len(code_rows)} NACE satırı + kodsuz: [{other_lbl}]" + (f"; tutarsız plaka: {bad[:10]}" if bad else ""))
    log.add(yil, sheet, "boş hücre sayısı (0 kabul edildi)", True, str(nones[0]))
    notes = [_clean(r[0]) for r in rows if r and isinstance(r[0], str) and re.match(r"\s*(\(\*|\*|Not|Kaynak|Source)", r[0])]
    if notes:
        log.add(yil, sheet, "tablo dipnotları", True, " || ".join(n[:200] for n in notes[:4]))
    return df


def _check_total(df, total, colmap: dict[str, int], yil, sheet, log: ParseLog, extra=()) -> None:
    """Σ il + Σ ile atanmamış satırlar = Toplam satırı. İle atanmamış hacim ayrıca raporlanır."""
    if total is None:
        log.add(yil, sheet, "Toplam satırı mevcut", False, "Toplam satırı bulunamadı")
        return
    for col, j in colmap.items():
        t = _num(total[j], f"{yil} {sheet} Toplam sütun {j+1}", [0])
        s = int(df[col].sum())
        x = sum(_num(r[j] if j < len(r) else None, "", [0]) for _, r in extra)
        detay = f"Σil={s} + ile atanmamış={x} ; toplam={t}"
        log.add(yil, sheet, f"Σ il + ile atanmamış = Toplam [{col}]", s + x == t, detay)
        if x:
            log.add(yil, sheet, f"ile atanmamış hacim [{col}]", True,
                    f"{x} ({100*x/t:.2f}%) — " + "; ".join(lbl[:50] for lbl, _ in extra))


# --------------------------------------------------------------------------- dış arayüz
def parse_year(yil: int, log: ParseLog) -> pd.DataFrame:
    """Bir yılın tüm SGK il tablolarını ayrıştırıp il düzeyinde birleştirir (81 satır)."""
    wb3 = openpyxl.load_workbook(yearbook_file(yil, "3"), read_only=True, data_only=True)
    wb1 = openpyxl.load_workbook(yearbook_file(yil, "1"), read_only=True, data_only=True)
    parts = [parse_kaza(wb3, yil, log), parse_olum(wb3, yil, log), parse_gig(wb3, yil, log),
             parse_sig(wb3, yil, log), parse_sigortali(wb1, yil, log)]
    out = parts[0]
    for p in parts[1:]:
        out = out.merge(p, on=["plaka", "yil"], how="outer", validate="one_to_one")
    if len(out) != 81:
        raise ValueError(f"{yil}: birleşik tablo {len(out)} satır")
    return out


def parse_all(years=None, log: ParseLog | None = None) -> tuple[pd.DataFrame, ParseLog]:
    from .paths import SGK_YEARS
    log = log or ParseLog()
    frames = [parse_year(y, log) for y in (years or SGK_YEARS)]
    return pd.concat(frames, ignore_index=True).sort_values(["plaka", "yil"]).reset_index(drop=True), log
