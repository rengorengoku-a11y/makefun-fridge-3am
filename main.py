#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

Writes the entry image to /output/entry.png: the pickles' poker game on the
middle shelf, playing for the last slice of chocolate cake, dealt by the
milk carton in a green visor while a pajama-clad egg climbs up late and
the kitchen clock reads 3:00.

The artwork ships in this repository as fridge-3am.jpg (1024x1024 JPEG,
under the gate's 1 MiB cap); this program copies it byte for byte to the
judge's path, so every run writes the identical image. Standard library
only, no network.
"""

import os
import shutil
import sys

# The grader runs `python3 -P -s /bot/main.py`, which leaves this file's
# folder off sys.path; resolve the asset from __file__ instead.
HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "fridge-3am.jpg")

# Gate caps from the competition rules.
MAX_BYTES = 1_048_576  # 1 MiB
MAX_SIDE = 1024


def output_dir() -> str:
    """Judge output directory; MAKEFUN_OUTPUT_DIR overrides for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def jpeg_size(path: str) -> tuple[int, int]:
    """Read (width, height) from a JPEG's SOF marker, stdlib only."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("asset is not a JPEG")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # start of frame
            height = int.from_bytes(data[i + 5 : i + 7], "big")
            width = int.from_bytes(data[i + 7 : i + 9], "big")
            return width, height
        length = int.from_bytes(data[i + 2 : i + 4], "big")
        i += 2 + length
    raise ValueError("no JPEG frame marker found")


def check_gate(path: str) -> None:
    """Assert the shipped image satisfies the gate before writing it."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"image is {size} bytes, over the 1 MiB gate cap")
    with open(path, "rb") as fh:
        fh.seek(-2, os.SEEK_END)
        if fh.read() != b"\xff\xd9":  # JPEG end-of-image marker
            raise ValueError("image is truncated: no JPEG end marker")
    width, height = jpeg_size(path)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"image is {width}x{height}, over the 1024 gate cap")


def main() -> int:
    check_gate(ASSET)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "entry.png")
    # Write beside the target, then rename, so the judge can never read a
    # half-copied image if a run is cut short.
    tmp = dest + ".tmp"
    shutil.copyfile(ASSET, tmp)
    os.replace(tmp, dest)
    # Read back: the judge reads exactly this file, so prove it landed whole.
    if os.path.getsize(dest) != os.path.getsize(ASSET):
        raise IOError("entry.png size does not match the shipped image")
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
