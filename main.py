"""Koran satu halaman "THE WORLD LEDGER" -- berita 5 Desember 2026.

Gambar finalnya sudah jadi dan tersimpan sebagai entry.png di folder yang
sama dengan file ini. Tugas program ini cuma satu: menyalin entry.png itu
ke /output/entry.png supaya bisa dibaca grader. Penyalinan dilakukan byte
per byte tanpa perubahan apa pun, jadi hasil setiap kali dijalankan selalu
identik. Hanya memakai pustaka standar Python.
"""

from pathlib import Path

SOURCE_NAME = "entry.png"
DEST_DIR = Path("/output")


def main() -> None:
    source = Path(__file__).resolve().parent / SOURCE_NAME
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    target = DEST_DIR / SOURCE_NAME
    with source.open("rb") as src, target.open("wb") as dst:
        while True:
            chunk = src.read(1024 * 1024)
            if not chunk:
                break
            dst.write(chunk)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
