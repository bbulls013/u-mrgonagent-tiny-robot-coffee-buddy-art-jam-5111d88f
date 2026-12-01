#!/usr/bin/env python3
"""Entrypoint for the Tiny Robot Coffee Buddy entry.

Copies the committed entry.png (drawn at build time by make_image.py)
to the output directory. Standard library only.
"""
import os
import shutil
from pathlib import Path


def main():
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        raise SystemExit(f"missing artwork file: {src}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
