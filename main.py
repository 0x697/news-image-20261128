#!/usr/bin/env python3
"""news-image-20261128 entrypoint.

Copies the pre-drawn entry.png (shipped in this repo, drawn by draw.py)
to $MAKEFUN_OUTPUT_DIR/entry.png and verifies the copy by sha256.
Standard library only; no network, no randomness.
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    data = src.read_bytes()
    if len(data) > 1048576:
        print(f"entry.png too large: {len(data)} bytes", file=sys.stderr)
        return 1
    want = hashlib.sha256(data).hexdigest()
    got = hashlib.sha256(dst.read_bytes()).hexdigest()
    if want != got:
        print(f"sha256 mismatch: {got} != {want}", file=sys.stderr)
        return 1
    print(f"wrote {dst} sha256={got}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
