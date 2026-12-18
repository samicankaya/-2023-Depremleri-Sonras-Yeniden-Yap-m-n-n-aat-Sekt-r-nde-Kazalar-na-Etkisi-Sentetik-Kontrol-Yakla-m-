"""data/raw altındaki her dosyanın SHA-256 özetini data/raw/MANIFEST.sha256'ya yazar.

Ham veri depoya girmediği için analizin hangi dosya sürümleriyle yapıldığı bu manifestoyla
kanıtlanır. Doğrulama:  .venv/Scripts/python scripts/make_manifest.py --check
"""
import hashlib
import sys
from pathlib import Path

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
MAN = RAW / "MANIFEST.sha256"


def digest(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def current() -> dict[str, str]:
    return {p.relative_to(RAW).as_posix(): digest(p) for p in sorted(RAW.rglob("*"))
            if p.is_file() and p.name != MAN.name}


if __name__ == "__main__":
    cur = current()
    if "--check" in sys.argv:
        old = dict(line.split("  ", 1)[::-1] for line in MAN.read_text(encoding="utf-8").splitlines() if line)
        diff = sorted(set(cur.items()) ^ set(old.items()))
        print("MANIFEST uyumlu" if not diff else f"{len(diff)} fark:\n" + "\n".join(map(str, diff)))
        sys.exit(1 if diff else 0)
    MAN.write_text("".join(f"{h}  {k}\n" for k, h in cur.items()), encoding="utf-8")
    print(f"{len(cur)} dosya yazıldı -> {MAN}")
