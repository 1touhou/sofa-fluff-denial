#!/usr/bin/env python3
"""Sofa Fluff Denial: Pairwise Image Judge entry.

Copies the bundled entry.png (a 1024x1024 picture of a golden retriever
sitting proudly amid exploded sofa cushion fluff, pretending it never
touched the cushion) to the output location the grader expects.

Standard library only: the grader environment has no Pillow, so the PNG
header is validated by hand.
"""

import binascii
import os
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB gate


def validate_png(data: bytes) -> None:
    """Raise ValueError unless data is a 1024x1024 PNG within the size gate."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if len(data) < 33 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    # First chunk after the signature must be IHDR: length(4) + type(4) +
    # width(4) + height(4) + ...
    ihdr_length = struct.unpack(">I", data[8:12])[0]
    ihdr_type = data[12:16]
    if ihdr_type != b"IHDR" or ihdr_length < 13:
        raise ValueError("entry.png first chunk is not a valid IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"entry.png is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    # Walk the whole chunk chain: every chunk must fit inside the file,
    # carry a correct CRC, and the file must end exactly at IEND (no
    # truncation, no trailing bytes a strict decoder might reject).
    offset = len(PNG_SIGNATURE)
    seen_idat = False
    while offset < len(data):
        if offset + 12 > len(data):
            raise ValueError("entry.png ends inside a chunk header")
        chunk_length = struct.unpack(">I", data[offset : offset + 4])[0]
        chunk_type = data[offset + 4 : offset + 8]
        chunk_end = offset + 12 + chunk_length
        if chunk_end > len(data):
            raise ValueError(f"entry.png chunk {chunk_type!r} overruns the file")
        stored_crc = struct.unpack(">I", data[chunk_end - 4 : chunk_end])[0]
        actual_crc = binascii.crc32(data[offset + 4 : chunk_end - 4]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise ValueError(f"entry.png chunk {chunk_type!r} has a bad CRC")
        if chunk_type == b"IDAT":
            seen_idat = True
        offset = chunk_end
        if chunk_type == b"IEND":
            if offset != len(data):
                raise ValueError("entry.png has trailing bytes after IEND")
            if not seen_idat:
                raise ValueError("entry.png has no IDAT image data")
            return
    raise ValueError("entry.png has no IEND chunk")


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1

    data = source.read_bytes()
    validate_png(data)

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    destination.write_bytes(data)

    written = destination.read_bytes()
    if written != data:
        print("output verification failed: bytes differ from source", file=sys.stderr)
        return 1
    validate_png(written)

    print(f"wrote {destination} ({len(written)} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
