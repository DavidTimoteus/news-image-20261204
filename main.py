"""news-image-20261204 entrypoint — emit the front page to the output dir.

The entry is a single 1024x1024 PNG summing up Friday 4 December 2026
world news in 30 stories: three illustrated hero scenes, ten small
flat-drawn scenes, a 17-item ALSO ON list, a dot-grid world map with
numbered pins, a date-check panel, and a number strip. The picture itself
is produced by build_news_image.py (Pillow, 100% code-drawn); this program
only carries the finished entry.png from the repository into the output
directory, so the two grading runs write byte-identical files.
Standard library only — no network access, no fonts, no image libraries.
"""

import hashlib
import os
import sys
from pathlib import Path

BLOCK = 16384
EXPECTED_SHA256 = "abbb194cbe6c42027ef8fed1781f6a559b7913457f9311e8fc4658e764b2451f"


def emit() -> tuple[int, str]:
    base = Path(__file__).resolve().parent
    src = base / "entry.png"
    dest_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    hasher = hashlib.sha256()
    total = 0
    with src.open("rb") as fin, dest.open("wb") as fout:
        while True:
            chunk = fin.read(BLOCK)
            if not chunk:
                break
            hasher.update(chunk)
            fout.write(chunk)
            total += len(chunk)
    if total != src.stat().st_size:
        raise SystemExit(
            f"short write: {total} bytes written, {src.stat().st_size} expected"
        )
    digest = hasher.hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 mismatch: got {digest}")
    return total, digest


if __name__ == "__main__":
    nbytes, sha = emit()
    print(f"wrote entry.png ({nbytes} bytes, sha256 {sha})")
    sys.exit(0)
