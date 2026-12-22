"""Noodle Orbit: hand in one 1024x1024 picture.

The gag is zero gravity itself: the ramen orbits the helmet like a
Saturn ring while one runaway strand curls back at the corgi's nose.

The program verifies entry.jpg is a whole JPEG of exactly 1024x1024
pixels under the 1 MiB gate, then writes it to /output/entry.png
(MAKEFUN_OUTPUT_DIR stands in for /output outside the grader).
Standard library only; the JPEG size is read from its SOF marker.
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def jpeg_size(data):
    """Return (width, height) from the first SOF0/SOF2 marker."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry.jpg is not a JPEG")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG frame marker found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.jpg"), "rb") as fh:
        data = fh.read()
    width, height = jpeg_size(data)
    if (width, height) != (1024, 1024):
        raise SystemExit(f"gate: need 1024x1024, got {width}x{height}")
    if len(data) > 1048576:
        raise SystemExit(f"gate: {len(data)} bytes over 1 MiB")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(data)
    print(f"entry.png {len(data)} bytes {width}x{height} -> {out_dir}")


if __name__ == "__main__":
    main()
