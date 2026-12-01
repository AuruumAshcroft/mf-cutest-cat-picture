"""Cutest Cat Picture Showdown — make.fun one-image entry.

Judge brief (from the bounty rules): at a glance the picture must be
cute, carry one small idea inside the frame, and show craft in light
and colour; it should feel fresh, not a generic cat photo.

The picture itself is an original AI-generated image: a tiny orange
kitten caught mid-yawn in a cardboard box that is too small for it,
lit by golden-hour light. This program does not edit the picture — it
copies ``cat.png`` byte-for-byte to ``/output/entry.png`` so the judge
sees exactly the file that was made.

Gate (bounty rules): the entry must be a whole PNG or JPEG, at most
1 MiB, and at most 1024 x 1024 pixels. The copy is validated after
writing: PNG signature, file size, and dimensions read from the PNG
IHDR header.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat.png")
DESTINATION = "/output/entry.png"

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(path):
    """Return (width, height) read from the PNG IHDR chunk header."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk where one is expected")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def validate_entry(path):
    """Check the copied entry against the bounty gate.

    Returns the (size in bytes, width, height) of the validated file.
    """
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(
            f"{path} is {size} bytes, gate allows at most "
            f"{MAX_BYTES} bytes (1 MiB)"
        )
    width, height = read_png_dimensions(path)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(
            f"entry is {width}x{height}, gate allows at most 1024x1024"
        )
    return size, width, height


def main():
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    # Byte-for-byte copy: no resize, no re-encode, no pixel touched.
    shutil.copyfile(SOURCE, DESTINATION)
    size, width, height = validate_entry(DESTINATION)
    print(f"entry.png: {width}x{height} PNG, {size} bytes — within gate")


if __name__ == "__main__":
    main()
