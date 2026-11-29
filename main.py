#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261129.

Copies the poster image held in this repository to the output directory
as entry.png. Python 3.13 standard library only, no network.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing from repository")
    shutil.copyfile(src, dst)
    # Deterministic by construction: the copy is byte-for-byte the
    # repository image, so two runs always write identical bytes.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copied entry.png has unexpected size")


if __name__ == "__main__":
    main()
