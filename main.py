#!/usr/bin/env python3
"""News image, 5 December 2026 — make.fun entry.

Copies the entry image (one picture summing up the world's news of
Saturday 5 December 2026) to /output/entry.png. The image was made
in-session from the day's reported news: the Hormuz F-16 pilot
rescue, Lagarde elected World Economic Forum chair, Trump seeking
a $1.5 trillion defence budget, Nvidia admitting a control
failure, the Papua unrest with 62 dead, and measles cases near
7,000 — the highest since 1991.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))


MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    src = os.path.join(HERE, "entry.png")
    dst = "/output/entry.png"
    if not os.path.exists(src):
        raise SystemExit("entry.png missing from the repository")
    if os.path.getsize(src) > MAX_BYTES:
        raise SystemExit(f"entry.png is over the {MAX_BYTES} byte limit")
    with open(src, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(f"entry.png is {width}x{height}, over the {MAX_DIM} limit")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
