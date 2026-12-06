import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    with open(src, "rb") as f:
        header = f.read(8)
    if header != PNG_MAGIC:
        raise ValueError("input bukan file PNG: 8 magic byte tidak cocok")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    if dst.stat().st_size != src.stat().st_size:
        raise RuntimeError(
            f"ukuran output ({dst.stat().st_size}) != ukuran input ({src.stat().st_size})"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
