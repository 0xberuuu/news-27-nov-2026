#!/usr/bin/env python3
"""Entry for make.fun news-image-20261127.

Copies the repository-held entry.png (a front page summing up the world
news of Friday 27 November 2026) to the output directory. Standard library
only, no network, deterministic: two runs write byte-identical output.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Fail loudly on a partial or corrupted copy instead of passing silently.
    if sha256(src) != sha256(dst):
        print("error: copied entry.png does not match the source", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
