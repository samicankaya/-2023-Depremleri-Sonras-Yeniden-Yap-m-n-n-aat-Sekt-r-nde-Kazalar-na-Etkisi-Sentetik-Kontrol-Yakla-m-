"""Uçtan uca veri hattı: ham dosyalar -> il × yıl paneli + veri sözlüğü + kalite raporu.

Çalıştırma (proje kökünden):
    .venv/Scripts/python scripts/build_panel.py

Çıktılar:
    data/processed/panel_il_yil.csv       analiz paneli (UTF-8, LF, ondalık nokta, tam hassasiyet)
    data/processed/kontrol_kaydi.csv      ayrıştırma kontrol kaydı
    docs/veri_sozlugu.md                  otomatik veri sözlüğü
    reports/veri_kalite_raporu.md         kalite raporu
Ham veri MANIFEST.sha256 ile uyuşmazsa veya ZORUNLU bir kontrol başarısız olursa çıktı yazılmaz
ve süreç 1 koduyla çıkar. SHA-256 LF satır sonlu baytlardan hesaplanır (platformdan bağımsız).
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
import warnings
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

from deprem_isg import __version__  # noqa: E402
from deprem_isg.checks import report_md, run_checks  # noqa: E402
from deprem_isg.panel import build_panel, data_dictionary_md  # noqa: E402
from deprem_isg.paths import DOCS, PROCESSED, REPORTS, ROOT  # noqa: E402


def _code_digest() -> str:
    """src/ ve scripts/ altındaki .py dosyalarının birleşik SHA-256'sı (satır sonu normalize)."""
    h = hashlib.sha256()
    for f in sorted([*(ROOT / "src").rglob("*.py"), *(ROOT / "scripts").glob("*.py")]):
        h.update(f.relative_to(ROOT).as_posix().encode())
        h.update(f.read_bytes().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def _git() -> str:
    try:
        h = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        dirty = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return (h or "commit yok") + ("+değişiklik" if dirty else "")
    except OSError:
        return "git yok"


def main() -> int:
    t0 = datetime.now()
    sys.path.insert(0, str(ROOT / "scripts"))
    from make_manifest import diff_manifest
    diff = diff_manifest()
    if diff:
        print(f"Ham veri MANIFEST ile uyuşmuyor ({len(diff)} fark) — çıktı yazılmadı:")
        print("\n".join(map(str, diff[:20])))
        return 1
    print("Panel kuruluyor…")
    df, log = build_panel()
    chk = run_checks(df, log)
    if len(chk["failed"]):
        print("ZORUNLU kontrol(ler) başarısız — çıktı yazılmadı:")
        print(chk["failed"].to_string())
        return 1

    PROCESSED.mkdir(parents=True, exist_ok=True)
    out = PROCESSED / "panel_il_yil.csv"
    df.to_csv(out, index=False, encoding="utf-8", lineterminator="\n")
    log.frame().to_csv(PROCESSED / "kontrol_kaydi.csv", index=False, encoding="utf-8", lineterminator="\n")
    sha = hashlib.sha256(out.read_bytes()).hexdigest()

    DOCS.mkdir(exist_ok=True)
    (DOCS / "veri_sozlugu.md").write_text(data_dictionary_md(df), encoding="utf-8")
    REPORTS.mkdir(exist_ok=True)
    meta = {"zaman": t0.strftime("%Y-%m-%d %H:%M"), "surum": __version__, "git": _git(),
            "kod_sha256": _code_digest(), "sha256": sha}
    (REPORTS / "veri_kalite_raporu.md").write_text(report_md(df, log, chk, meta), encoding="utf-8")

    s = chk["sonuclar"]
    print(f"Tamam: {out.relative_to(ROOT)} ({len(df)}×{df.shape[1]}), sha256={sha[:12]}")
    lf = log.frame()
    k = lf[lf.sinif == "KONTROL"]
    print(f"Ayrıştırma kontrolleri: {(k.sonuc == 'GEÇTİ').sum()}/{len(k)} geçti (+{len(lf) - len(k)} bilgi kaydı); "
          f"panel ZORUNLU: {((s.sinif == 'ZORUNLU') & (s.sonuc == 'GEÇTİ')).sum()}/{(s.sinif == 'ZORUNLU').sum()}; "
          f"aykırı sıçrama: {len(chk['aykiri'])}; süre {(datetime.now() - t0).seconds}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
