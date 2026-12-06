"""Copy the prepared front-page image to the make.fun output folder."""

import os
import shutil
from pathlib import Path


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.png"


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise SystemExit("entry.png is missing beside main.py")
    target = output_path()
    shutil.copyfile(source, target)
    if target.stat().st_size == 0:
        raise SystemExit("copied entry.png is empty")


if __name__ == "__main__":
    main()
