#!/usr/bin/env python3
"""Deliver the wordless cat-crime-scene illustration to the grader.

The entry is a single square PNG. Before copying it anywhere this
script reads the PNG header itself, so a truncated file, a JPEG in
disguise, or an image of the wrong size fails loudly here instead of
quietly scoring nothing after submission.
"""

import hashlib
import os
import shutil
import struct
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    with path.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} does not start with a PNG signature")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk after its signature")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def output_directory():
    """Where the grader expects the entry file to land."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    directory = Path(chosen)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing entry image: {source}")

    width, height = png_dimensions(source)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"entry.png is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )

    target = output_directory() / "entry.png"
    shutil.copyfile(source, target)

    # A short copy would still open as a picture in some viewers, so
    # compare digests rather than trusting the byte count alone.
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    if digest(source) != digest(target):
        raise IOError("copied entry.png differs from the original")
    print(f"entry.png: {width}x{height} PNG, {target.stat().st_size} bytes")
    print(f"sha256: {digest(target)}")
    print(f"written to {target}")


if __name__ == "__main__":
    main()
