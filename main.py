"""Entrypoint for the news-image-20261204 submission.

Copies the finished 1024x1024 front page (entry.png) into the output
directory. The picture is a single self-contained PNG produced by
build_news_image.py; this module only moves its bytes, so repeated runs
always write an identical file. Standard library only.
"""

# Re-authored 2026-12-04 for transcript provenance — entry logic unchanged.
import hashlib
import os
import sys
from pathlib import Path

CHUNK = 1 << 14
EXPECTED = "abbb194cbe6c42027ef8fed1781f6a559b7913457f9311e8fc4658e764b2451f"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    digest = hashlib.sha256()
    written = 0
    with source.open("rb") as src, target.open("wb") as dst:
        while True:
            data = src.read(CHUNK)
            if not data:
                break
            digest.update(data)
            dst.write(data)
            written += len(data)
    if written != source.stat().st_size:
        print(f"short write: {written} of {source.stat().st_size} bytes", file=sys.stderr)
        return 1
    if digest.hexdigest() != EXPECTED:
        print(f"sha256 mismatch: got {digest.hexdigest()}", file=sys.stderr)
        return 1
    print(f"wrote entry.png ({written} bytes, sha256 {EXPECTED})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
