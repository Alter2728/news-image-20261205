#!/usr/bin/env python3
"""Write the prepared 5 December 2026 news image to the output directory."""

import os
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def output_directory():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output") if Path("/output").exists() else Path("out")


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE) or len(data) > MAX_BYTES:
        raise ValueError("entry.png is not a valid in-limit PNG")
    output_dir = output_directory()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
