"""Run the news-image-20261204 entry.

The front page is a finished 1024x1024 PNG drawn by build_news_image.py.
This entrypoint only places a verified copy of it where the grader looks
for the output, so running it twice always yields the same bytes.
Standard library only; no network, no rendering here.
"""

import hashlib
import os
from pathlib import Path

SOURCE_NAME = "entry.png"
TARGET_SHA256 = "c689c59d0a5b6e9358b32e3603fe6e5df4b950a1516f27b63a6c7797d5f2a306"
TARGET_MD5 = "4bf3bdabf5559bd503770ac8e37bc813"


def entry_bytes() -> bytes:
    here = Path(__file__).resolve().parent
    data = (here / SOURCE_NAME).read_bytes()
    if hashlib.sha256(data).hexdigest() != TARGET_SHA256:
        raise SystemExit("entry.png sha256 mismatch: refusing to emit")
    return data


def emit() -> None:
    payload = entry_bytes()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / SOURCE_NAME
    destination.write_bytes(payload)
    check = hashlib.md5(destination.read_bytes()).hexdigest()
    if check != TARGET_MD5:
        raise SystemExit(f"output md5 mismatch after write: {check}")
    print(f"entry.png ready: {len(payload)} bytes at {destination}")


if __name__ == "__main__":
    emit()
