"""Copy the bundled corgi portrait to the competition output and verify it."""

import hashlib
from pathlib import Path
import struct
import sys
import zlib


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def verify_png(data: bytes) -> tuple[int, int]:
    """Read the first PNG chunk without an external image library."""
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("output does not have the PNG signature")
    if len(data) > MAX_BYTES:
        raise ValueError(f"output exceeds the {MAX_BYTES:,}-byte limit")
    if len(data) < 33:
        raise ValueError("output is too short to contain a complete IHDR chunk")
    length, kind = struct.unpack(">I4s", data[8:16])
    if kind != b"IHDR" or length != 13:
        raise ValueError("the first PNG chunk must be a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if not (1 <= width <= MAX_DIMENSION and 1 <= height <= MAX_DIMENSION):
        raise ValueError(f"invalid dimensions: {width}x{height}")
    # Walk every chunk so a truncated or damaged file cannot pass as a whole PNG.
    offset = 8
    saw_pixels = False
    while offset < len(data):
        if len(data) - offset < 12:
            raise ValueError("output ends inside a PNG chunk header or checksum")
        chunk_length, chunk_kind = struct.unpack(">I4s", data[offset:offset + 8])
        end = offset + 12 + chunk_length
        if end > len(data):
            raise ValueError("output contains a truncated PNG chunk")
        expected_crc = struct.unpack(">I", data[end - 4:end])[0]
        actual_crc = zlib.crc32(data[offset + 4:end - 4]) & 0xFFFFFFFF
        if actual_crc != expected_crc:
            raise ValueError(f"PNG chunk checksum failed at byte {offset}")
        saw_pixels = saw_pixels or chunk_kind == b"IDAT"
        if chunk_kind == b"IEND":
            if chunk_length != 0 or end != len(data) or not saw_pixels:
                raise ValueError("PNG must end at an empty IEND after image data")
            return width, height
        offset = end
    raise ValueError("output has no closing IEND chunk")


def main() -> int:
    asset = Path(__file__).resolve().parent / "assets" / "cute-dog.png"
    output = Path("/output/entry.png")
    try:
        source = asset.read_bytes()
        verify_png(source)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(source)
        result = output.read_bytes()
        width, height = verify_png(result)
        digest = hashlib.sha256(result).hexdigest()
        if digest != hashlib.sha256(source).hexdigest():
            raise ValueError("output SHA-256 does not match the bundled asset")
    except (OSError, ValueError, struct.error) as error:
        print(f"Entry verification failed: {error}", file=sys.stderr)
        return 1
    print(f"Verified PNG: {output}")
    print(f"Size: {len(result):,} bytes; dimensions: {width}x{height}")
    print(f"SHA-256: {digest}; matches bundled asset: yes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
