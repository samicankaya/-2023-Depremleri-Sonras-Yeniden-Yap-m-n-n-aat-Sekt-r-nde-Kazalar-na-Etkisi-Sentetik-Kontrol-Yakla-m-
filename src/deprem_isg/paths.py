"""Proje dizinleri. Tüm yollar proje köküne göre çözülür; çalışma dizininden bağımsızdır."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
RAW = DATA / "raw"
RAW_EXTERNAL = RAW / "external"
INTERIM = DATA / "interim"
PROCESSED = DATA / "processed"
CONFIG = ROOT / "config"
REPORTS = ROOT / "reports"
DOCS = ROOT / "docs"

SGK_YEARS = tuple(range(2016, 2026))
