"""data/raw altındaki her dosyanın SHA-256 özetini data/raw/MANIFEST.sha256'ya yazar.

Ham veri depoya girmediği için analizin hangi dosya sürümleriyle yapıldığı bu manifestoyla
kanıtlanır. build_panel.py her çalıştırmada önce bu doğrulamayı yapar.

    .venv/Scripts/python scripts/make_manifest.py           # doğrula (varsayılan)
    .venv/Scripts/python scripts/make_manifest.py --write   # bilinçli güncelleme: yeniden yaz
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


def diff_manifest() -> list[tuple[str, str]]:
    """Manifesto ile diskteki dosyalar arasındaki farklar ((yol, özet) çiftleri); boşsa uyumlu."""
    if not MAN.exists():
        return [("MANIFEST.sha256", "yok")]
    old = dict(line.split("  ", 1)[::-1] for line in MAN.read_text(encoding="utf-8").splitlines() if line)
    return sorted(set(current().items()) ^ set(old.items()))


if __name__ == "__main__":
    if "--write" in sys.argv:
        cur = current()
        MAN.write_text("".join(f"{h}  {k}\n" for k, h in cur.items()), encoding="utf-8", newline="\n")
        print(f"{len(cur)} dosya yazıldı -> {MAN}")
        sys.exit(0)
    diff = diff_manifest()
    print("MANIFEST uyumlu" if not diff else f"{len(diff)} fark:\n" + "\n".join(map(str, diff)))
    sys.exit(1 if diff else 0)
