#!/usr/bin/env python3
"""Entry for make.fun news-image-20261205.

Copies the pre-rendered newspaper image (koran-05des-v5-navy) to
/output/entry.png. Pure standard library, deterministic: the same
bytes are written on every run.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
