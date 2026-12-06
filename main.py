#!/usr/bin/env python3
"""Reproduce the entry image for make.fun news-image-20261205.

Copies entry.png (in the same directory as this script) to
/output/entry.png, byte for byte, deterministically.
Pure Python standard library only.
"""

import os
import shutil

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        magic = f.read(8)
    if magic != PNG_MAGIC:
        raise ValueError("entry.png is not a valid PNG file "
                         "(bad magic bytes)")

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)

    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(dst)
    if dst_size != src_size:
        raise ValueError(
            "output size mismatch: copied %d bytes, expected %d bytes"
            % (dst_size, src_size))


if __name__ == "__main__":
    main()
