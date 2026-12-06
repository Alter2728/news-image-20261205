# A little courier for the 5 December front page picture, moving it without repainting a pixel.
import os
import shutil
from pathlib import Path


def ferry_frontpage_20261205() -> Path:
    beside_me_20261205 = Path(__file__).resolve().parent
    source_png_20261205 = beside_me_20261205 / "entry.png"
    if not source_png_20261205.is_file():
        raise SystemExit(f"Missing source image: {source_png_20261205}")
    destination_dir_20261205 = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir_20261205.mkdir(parents=True, exist_ok=True)
    landed_png_20261205 = destination_dir_20261205 / "entry.png"
    shutil.copyfile(source_png_20261205, landed_png_20261205)
    if landed_png_20261205.stat().st_size == 0:
        raise SystemExit(f"Copied image is empty: {landed_png_20261205}")
    return landed_png_20261205


if __name__ == "__main__":
    print(ferry_frontpage_20261205())
