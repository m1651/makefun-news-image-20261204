"""news-image-20261204 entry.

Writes the front-page image of Friday 4 December 2026's world news to
the output directory. The image is bundled in this repository as
entry.png; this program just copies it, byte for byte, so both grading
runs produce identical output. Standard library only, no network.
"""

import hashlib
import os
import shutil
import struct
import sys

IMAGE_NAME = "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path: str) -> tuple:
    """Width and height from a PNG file's IHDR chunk."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError("bundled image is not a PNG")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, IMAGE_NAME)
    shutil.copyfile(source, target)
    # Confirm the copy is whole and inside the competition's gate limits.
    size = os.path.getsize(target)
    width, height = png_size(target)
    if size > MAX_BYTES:
        raise SystemExit(f"{IMAGE_NAME} is {size} bytes, over the 1 MiB cap")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"{IMAGE_NAME} is {width}x{height}, over 1024x1024")
    digest = hashlib.sha256(open(target, "rb").read()).hexdigest()
    print(f"wrote {target} ({width}x{height}, {size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
