"""SGK İstatistik Yıllığı (2016–2025) Excel ayrıştırıcıları.

Tasarım ilkeleri
----------------
1. Tablo numarası yıla göre değiştiği için (ör. il×kaza tablosu 2016'da 3.2, 2017'de 3.1.5,
   2018+ 3.1.4) sayfalar **başlık metnine göre** bulunur; tam olarak bir eşleşme zorunludur.
2. Sütunlar sabit indeksle okunur; ancak okunan HER sütunun başlık etiketi önceden doğrulanır
   (`_assert_header`, kısa sayısal etiketlerde tam eşitlik). Başlık düzeni değişirse ayrıştırıcı hata
   verir. Başlık sağlam kalıp yalnız veri sütunları kayarsa bunu ancak altın değer testleri yakalar.
   Tablo başlığındaki yıl, istenen yılla karşılaştırılır (yanlış klasöre konmuş dosyaya karşı).
3. Her il satırında iç tutarlılık (Erkek+Kadın=Toplam, alt kırılımlar toplamı) ve tablo
   düzeyinde il toplamı = "Toplam" satırı kontrol edilir. Sonuçlar `ParseLog`a yazılır.
4. İl satırlarında boş hücre (None) bulunması KALDI sayılır (önbelleksiz formül hücreleri openpyxl'de
   None gelir). Metin hücrede yalnız tamsayı / binlik noktalı tamsayı kabul edilir; gerisi hata verir.
5. Kayıtlar iki sınıftır: KONTROL (geçti/kaldı) ve BİLGİ (her zaman bilgi; kontrol sayımına girmez).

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
    totals: dict = field(default_factory=dict)      # (yil, değişken) -> il tablosundaki SGK "Toplam"

    def add(self, yil: int, tablo: str, kontrol: str, sonuc: bool, detay: str = "") -> None:
        self.records.append({"yil": yil, "tablo": tablo, "sinif": "KONTROL", "kontrol": kontrol,
                             "sonuc": "GEÇTİ" if sonuc else "KALDI", "detay": detay})

    def info(self, yil: int, tablo: str, konu: str, detay: str = "") -> None:
        self.records.append({"yil": yil, "tablo": tablo, "sinif": "BİLGİ", "kontrol": konu,
                             "sonuc": "BİLGİ", "detay": detay})

    def frame(self) -> pd.DataFrame:
        return pd.DataFrame(self.records, columns=["yil", "tablo", "sinif", "kontrol", "sonuc", "detay"])


def _clean(x: object) -> str:
    return WS.sub(" ", str(x)).strip() if x is not None else ""


_INT_TEXT = re.compile(r"[0-9]{1,3}(\.[0-9]{3})+|[0-9]+")


def _num(x: object, ctx: str, none_counter: list[int]) -> int:
    """Hücreyi tamsayıya çevirir.

    None, '', '-' -> 0 ve sayaç artar. int/float tamsayı olmalı. Metinde yalnız '1234' veya
    binlik noktalı '1.234' kabul edilir; '1,234', '2.5', '12,7' gibi belirsiz biçimler hata verir.

    >>> c = [0]; [_num(v, "t", c) for v in (5, 7.0, "1.234", "12", None, "-")], c[0]
    ([5, 7, 1234, 12, 0, 0], 2)
    >>> _num("1,234", "t", [0])
    Traceback (most recent call last):
    ValueError: t: tamsayı biçiminde olmayan metin '1,234'
    """
    if x is None:
        none_counter[0] += 1
        return 0
    if isinstance(x, bool):
        raise ValueError(f"{ctx}: mantıksal değer {x!r}")
    if isinstance(x, (int, float)):
        if x != x or float(x) != int(x):
            raise ValueError(f"{ctx}: tamsayı olmayan değer {x!r}")
        return int(x)
    s = str(x).strip()
    if s in ("", "-", "–"):
        none_counter[0] += 1
        return 0
    if s.startswith("="):
        raise ValueError(f"{ctx}: formül hücresinin önbellek değeri yok ({s[:30]})")
    if not _INT_TEXT.fullmatch(s):
        raise ValueError(f"{ctx}: tamsayı biçiminde olmayan metin {x!r}")
    return int(s.replace(".", ""))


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


def find_sheet(wb, pattern: str, yil: int, years: set[int] | None = None) -> tuple[str, list[tuple]]:
    """Katlanmış başlığı ASCII regex ile eşleşen TEK sayfayı bulur; (sayfa_adı, satırlar).

    İçindekiler sayfaları atlanır. Başlıktaki yıl(lar) `years` kümesine (varsayılan {yil}) eşit olmalı.
    """
    rx = re.compile(pattern)
    hits = []
    for name in wb.sheetnames:
        if "icindekiler" in fold(name):
            continue
        ws = wb[name]
        if rx.search(fold(_sheet_title(ws))):
            hits.append(name)
    if len(hits) != 1:
        raise LookupError(f"{yil}: '{pattern}' için {len(hits)} sayfa eşleşti: {hits}")
    title = _sheet_title(wb[hits[0]])
    found = set(re.findall(r"\b(20\d\d)\b", title))
    if found != {str(y) for y in (years or {yil})}:
        raise ValueError(f"{yil}: '{hits[0]}' başlığındaki yıl {sorted(found)} — dosya yanlış yıl klasöründe olabilir")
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


def _assert_header(rows, h: int, spec: dict[tuple[int, int], str], yil: int, sheet: str) -> None:
    """spec: {(başlık satırına göre ofset, sütun): beklenen etiket}. Sayısal etiketlerde ('2', '3',
    '4') hücrenin ilk sözcüğü tam eşit olmalı; diğerlerinde büyük/küçük harf duyarsız alt dize."""
    for (di, j), exp in spec.items():
        got = _cell(rows, h + di, j)
        ok = (got.split()[:1] == [exp]) if exp.isdigit() else (exp.lower() in got.lower())
        if not ok:
            raise AssertionError(f"{yil} {sheet}: satır {h+di+1} sütun {j+1} '{exp}' bekleniyordu, '{got[:40]}' bulundu")


_EKT = ["Erkek", "Kadın", "Toplam"]
_SURE = ["(çalışır)", "(iş göremez)", "2", "3", "4", "5+"]
KAZA_SPEC = {(0, 2): "göremezlik", (0, 17): "Meslek", (1, 2): "Erkek", (1, 8): "Kadın", (1, 14): "Toplam",
             **{(2, 2 + o): b for o, b in enumerate(_SURE)}, **{(2, 8 + o): b for o, b in enumerate(_SURE)},
             **{(2, 14 + o): b for o, b in enumerate(_EKT + _EKT)}}
GIG_SPEC = {(0, 2): "(Ayakta)", (0, 12): "(Hastanede yatarak)", (0, 22): "Ayakta+ Yatarak",
            (1, 2): "Erkek", (1, 7): "Kadın", (1, 12): "Erkek", (1, 17): "Kadın",
            **{(2, 2 + 5 * b + o): g for b in range(4) for o, g in enumerate(["1", "2", "3", "4", "5+"])},
            (2, 22): "Erkek", (2, 23): "Kadın"}
SIG_SPEC = {(0, 2): "yılı içinde", (0, 8): "Geçmiş", (0, 14): "Toplam",
            **{(1, j): "İş kazası" for j in (2, 8, 14)}, **{(1, j): "Meslek" for j in (5, 11, 17)},
            **{(2, 2 + o): b for o, b in enumerate(_EKT * 6)}}
OLUM_SPEC = {(0, 2): "İş kazası", (0, 5): "Meslek"}
OLUM_SUB_SPEC = {(0, 2 + o): b for o, b in enumerate(_EKT + _EKT)}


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
            code = str(r[0]).strip() if r[0] is not None else ""
            if label is not r[0] and code.isdigit() and int(code) != p:
                raise ValueError(f"{yil} {sheet}: il kodu {code} ile il adı {label!r} (plaka {p}) uyuşmuyor")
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
    _assert_header(rows, h, KAZA_SPEC, yil, sheet)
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
    _log_nones(log, yil, sheet, nones)
    return df


def parse_olum(wb, yil: int, log: ParseLog) -> pd.DataFrame:
    """İl × yıl içinde iş kazası / meslek hastalığı sonucu ölen sayısı.

    Sütunlar: 2/3/4 iş kazası E/K/Toplam; 5/6/7 meslek hastalığı E/K/Toplam.
    """
    sheet, rows = find_sheet(wb, PAT_OLUM, yil)
    h = _header_row(rows, yil, sheet)
    _assert_header(rows, h, OLUM_SPEC, yil, sheet)
    sub = next(i for i in range(h, h + 4) if "erkek" in _cell(rows, i, 2).lower())
    _assert_header(rows, sub, OLUM_SUB_SPEC, yil, sheet)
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
    _log_nones(log, yil, sheet, nones)
    return df


def parse_gig(wb, yil: int, log: ParseLog) -> pd.DataFrame:
    """İl × iş kazası kaynaklı geçici iş göremezlik süresi (gün).

    Sütunlar: 2–11 ayakta (E 2–6, K 7–11), 12–21 hastanede yatarak (E 12–16, K 17–21),
    22/23 toplam (ayakta+yatarak) E/K.
    """
    sheet, rows = find_sheet(wb, PAT_GIG, yil)
    h = _header_row(rows, yil, sheet)
    _assert_header(rows, h, GIG_SPEC, yil, sheet)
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
            log.info(yil, sheet, "ile atanmamış hacim [gig_gun]", f"{x} ({100*x/tv:.2f}%)")
    else:
        log.add(yil, sheet, "Toplam satırı mevcut", False, "Toplam satırı bulunamadı")
    _log_nones(log, yil, sheet, nones)
    return df


def parse_sig(wb, yil: int, log: ParseLog) -> pd.DataFrame:
    """İl × yıl içinde sürekli iş göremezlik geliri bağlanan sayısı.

    Bloklar: 2–7 o yıl geçirilen kaza/MH; 8–13 geçmiş yıllarda geçirilen; 14–19 toplam.
    Her blokta: iş kazası E/K/T, meslek hastalığı E/K/T.
    """
    sheet, rows = find_sheet(wb, PAT_SIG, yil)
    h = _header_row(rows, yil, sheet)
    _assert_header(rows, h, SIG_SPEC, yil, sheet)
    il_rows, total, extra = _il_and_total_rows(rows, h + 3, yil, sheet)
    nones, recs, bad = [0], [], []
    for p, r in il_rows.items():
        v = [_num(r[j], f"{yil} {sheet} plaka {p} sütun {j+1}", nones) for j in range(2, 20)]
        ik_yil, ik_gecmis, ik_top = v[2], v[8], v[14]
        if (ik_yil + ik_gecmis != ik_top or v[5] + v[11] != v[17]
                or any(v[b] + v[b + 1] != v[b + 2] for b in range(0, 18, 3))):
            bad.append(p)
        recs.append({"plaka": p, "yil": yil, "sig_ik": ik_top, "sig_ik_ayniyil": ik_yil, "sig_mh": v[17]})
    log.add(yil, sheet, "il satırı iç tutarlılık (aynı yıl+geçmiş=toplam, E+K=T)", not bad, f"tutarsız plaka: {bad}" if bad else "")
    df = pd.DataFrame(recs)
    _check_total(df, total, {"sig_ik": 16, "sig_mh": 19}, yil, sheet, log, extra)
    _log_nones(log, yil, sheet, nones)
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
    for p, j in list(pos.items()) + [(0, genel)]:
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
    _log_nones(log, yil, sheet, nones)
    notes = [_clean(r[0]) for r in rows if r and isinstance(r[0], str) and re.match(r"\s*(\(\*|\*|Not|Kaynak|Source)", r[0])]
    if notes:
        log.info(yil, sheet, "tablo dipnotları", " || ".join(n[:200] for n in notes[:4]))
    # Sınıflama izleme: inşaat satır etiketleri (NACE Rev.2 → Rev.2.1 geçişi 2025)
    lbl = " | ".join(f"{code_of(r)} {_clean(r[1])[:60]}" for r in insaat)
    log.info(yil, sheet, f"NACE sınıflaması: {len(code_rows)} bölüm; inşaat satırları", lbl)
    return df


def _log_nones(log: ParseLog, yil: int, sheet: str, nones: list[int]) -> None:
    log.add(yil, sheet, "il hücrelerinde boş (None) yok", nones[0] == 0,
            f"{nones[0]} boş hücre 0 kabul edildi" if nones[0] else "")


def _check_total(df, total, colmap: dict[str, int], yil, sheet, log: ParseLog, extra=()) -> None:
    """Σ il + Σ ile atanmamış satırlar = Toplam satırı. İle atanmamış hacim ayrıca raporlanır."""
    if total is None:
        log.add(yil, sheet, "Toplam satırı mevcut", False, "Toplam satırı bulunamadı")
        return
    for col, j in colmap.items():
        t = _num(total[j], f"{yil} {sheet} Toplam sütun {j+1}", [0])
        log.totals[(yil, col)] = t
        s = int(df[col].sum())
        x = sum(_num(r[j] if j < len(r) else None, "", [0]) for _, r in extra)
        detay = f"Σil={s} + ile atanmamış={x} ; toplam={t}"
        log.add(yil, sheet, f"Σ il + ile atanmamış = Toplam [{col}]", s + x == t, detay)
        if x:
            log.info(yil, sheet, f"ile atanmamış hacim [{col}]",
                     f"{x} ({100*x/t:.2f}%) — " + "; ".join(lbl[:50] for lbl, _ in extra))


PAT_ULUSAL_KAZA = r"sigortali sayilarinin ekonomik faaliyet"
PAT_ULUSAL_OLUM = r"olenlerin ekonomik faaliyet"
PAT_SIGORTALI_SERI = r"zorunlu sigortalilarin ve is yerlerinin ile gore dagilimi"


def check_ulusal(wb, yil: int, log: ParseLog) -> None:
    """Bağımsız çapraz kontrol: ekonomik faaliyet (NACE) tablosunun genel toplamı = il tablosunun
    'Toplam' satırı (= Σ il + ile atanmamış). İki tablo SGK'da ayrı kırılımlardan üretilir."""
    for pat, col, j, spec in ((PAT_ULUSAL_KAZA, "kaza", 17, {(1, 15): "Toplam", (0, 3): "göremezlik"}),
                              (PAT_ULUSAL_OLUM, "olum", 5, {(0, 3): "İş kazası", (2, 5): "Toplam"})):
        sheet, rows = find_sheet(wb, pat, yil)
        h = next(i for i, r in enumerate(rows[:15]) if r and isinstance(r[0], str) and norm(r[0]).startswith("ekonomik"))
        _assert_header(rows, h, spec, yil, sheet)
        tots = [r for r in rows[h:] if r and isinstance(r[0], str) and norm(r[0]).startswith("toplam")]
        if len(tots) != 1:
            raise LookupError(f"{yil} {sheet}: {len(tots)} Toplam satırı")
        nat = _num(tots[0][j], f"{yil} {sheet} Toplam", [0])
        il_t = log.totals.get((yil, col))
        log.add(yil, sheet, f"NACE tablosu genel toplamı = il tablosu Toplam [{col}]", nat == il_t,
                f"NACE={nat} il tablosu={il_t}")


def parse_sigortali_seri(log: ParseLog, kaynak_yil: int = 2025) -> pd.DataFrame:
    """En güncel yıllığın Tablo 1.10'u: il × yıl zorunlu sigortalı ve işyeri, revize seri.

    SGK 2016 Tablo 1.11 sigortalı sayısına stajyer/kursiyerleri de katmıştır (Σ fark 359.345 =
    2016 stajyer-kursiyer sayısı); güncel yıllıklar 2016'yı revize ederek yayımlar. Panelin ana
    `sigortali` serisi bu tablodan gelir (tur 1 denetimi R-01/H-01).
    """
    wb = openpyxl.load_workbook(yearbook_file(kaynak_yil, "1"), read_only=True, data_only=True)
    try:
        years = set(range(2016, kaynak_yil + 1))
        sheet, rows = find_sheet(wb, PAT_SIGORTALI_SERI, kaynak_yil, years={2016, kaynak_yil})
    finally:
        wb.close()
    h = _header_row(rows, kaynak_yil, sheet)
    n = len(years)
    _assert_header(rows, h, {(0, 2): "İş yeri", (0, 2 + n): "Zorunlu sigortalı"}, kaynak_yil, sheet)
    ycols = {int(_cell(rows, h + 1, j)): j for j in range(2, 2 + 2 * n) if _cell(rows, h + 1, j).isdigit()}
    if sorted(ycols) != sorted(years) or len(ycols) != n:
        raise AssertionError(f"{sheet}: yıl sütunları {sorted(ycols)}")
    y_isyeri = {int(_cell(rows, h + 1, j)): j for j in range(2, 2 + n)}
    y_sig = {int(_cell(rows, h + 1, j)): j for j in range(2 + n, 2 + 2 * n)}
    il_rows, total, extra = _il_and_total_rows(rows, h + 2, kaynak_yil, sheet)
    nones, recs = [0], []
    for p, r in il_rows.items():
        for y in sorted(years):
            recs.append({"plaka": p, "yil": y,
                         "isyeri_t110": _num(r[y_isyeri[y]], f"{sheet} {p} {y}", nones),
                         "sigortali_t110": _num(r[y_sig[y]], f"{sheet} {p} {y}", nones)})
    df = pd.DataFrame(recs)
    for y in sorted(years):
        for col, cols in (("isyeri_t110", y_isyeri), ("sigortali_t110", y_sig)):
            t = _num(total[cols[y]], f"{sheet} Toplam", [0])
            x = sum(_num(r[cols[y]], "", [0]) for _, r in extra)
            s = int(df.loc[df.yil == y, col].sum())
            log.add(y, sheet + f" ({kaynak_yil} yıllığı)", f"Σ il + ile atanmamış = Toplam [{col}]", s + x == t,
                    f"Σil={s} + ile atanmamış={x} ; toplam={t}")
    _log_nones(log, kaynak_yil, sheet, nones)
    return df


# --------------------------------------------------------------------------- dış arayüz
def parse_year(yil: int, log: ParseLog) -> pd.DataFrame:
    """Bir yılın tüm SGK il tablolarını ayrıştırıp il düzeyinde birleştirir (81 satır)."""
    wb3 = openpyxl.load_workbook(yearbook_file(yil, "3"), read_only=True, data_only=True)
    wb1 = openpyxl.load_workbook(yearbook_file(yil, "1"), read_only=True, data_only=True)
    try:
        parts = [parse_kaza(wb3, yil, log), parse_olum(wb3, yil, log), parse_gig(wb3, yil, log),
                 parse_sig(wb3, yil, log), parse_sigortali(wb1, yil, log)]
        check_ulusal(wb3, yil, log)
    finally:
        wb3.close()
        wb1.close()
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
    df = pd.concat(frames, ignore_index=True)
    # Ana sigortalı serisi: güncel yıllığın revize Tablo 1.10'u; yıllık Tablo 1.11 değeri ayrıca saklanır.
    seri = parse_sigortali_seri(log)
    df = df.rename(columns={"sigortali": "sigortali_t111"}).merge(seri, on=["plaka", "yil"], how="left",
                                                                  validate="one_to_one")
    for y, g in df.groupby("yil"):
        d = g.sigortali_t110 - g.sigortali_t111
        dif = g.loc[d != 0, ["plaka"]].assign(fark=d[d != 0])
        detay = (f"{len(dif)} ilde fark; Σ fark={int(d.sum())}; en büyük: "
                 + ", ".join(f"{int(r.plaka)}:{int(r.fark)}" for r in dif.reindex(dif.fark.abs().sort_values(ascending=False).index).head(5).itertuples())
                 if len(dif) else "fark yok")
        log.info(y, "Tablo 1.10 (revize) − Tablo 1.11 (yıllık)", "sigortalı revizyonu", detay)
        di = g.isyeri_t110 - g.isyeri
        log.info(y, "Tablo 1.10 (revize) − Tablo 1.11 (yıllık)", "işyeri revizyonu",
                 f"{int((di != 0).sum())} ilde fark; Σ fark={int(di.sum())}; maks |fark|={int(di.abs().max())}")
        if y >= 2019:   # 2016 (stajyer) ve 2018 (±2 sınıflama) dışında birebir beklenir
            log.add(y, "Tablo 1.10 vs 1.11", "sigortalı iki tabloda aynı (2019+)", bool((d == 0).all()), "")
    df["sigortali"] = df.sigortali_t110
    df = df.drop(columns=["isyeri_t110", "sigortali_t110"])
    return df.sort_values(["plaka", "yil"]).reset_index(drop=True), log
