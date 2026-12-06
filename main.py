"""Entry news-image-20261205: koran "THE WORLD LEDGER", 5 Desember 2026.

Satu halaman koran berisi 40 cerita berita 5 Desember 2026: masthead navy
(#14223D) dengan judul 100pt, hero, grid 13 kartu, daftar ALSO 27 item,
peta dunia dengan pin merah, DATE CHECK, dan footer status (CONFIRMED 12 /
OFFICIAL 1 / REPORTED 26 / PENDING 1). Angka BY THE NUMBERS di-center.
Program ini menyalin file entry.png yang ada di sampingnya ke
/output/entry.png. Pure Python stdlib, deterministik: dua run menghasilkan
byte yang identik.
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
    print("wrote", dst)


if __name__ == "__main__":
    main()
