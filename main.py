#!/usr/bin/env python3
"""Entrypoint for news-image-20261128: copies entry.png to the output dir.

Stdlib only. Idempotent: running it twice writes identical bytes.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
