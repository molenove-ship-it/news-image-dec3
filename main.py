#!/usr/bin/env python3
"""news-image-dec3: write the 3 December 2026 front-page image to /output/entry.png.

Deterministic: copies the repo-held entry.png byte-for-byte. No network,
no randomness, no input. Self-checks the output (valid PNG signature and
IHDR dimensions, at most 1 MiB, at most 1024x1024) and prints its sha256.
"""
import hashlib
import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
OUTPUT = Path("/output/entry.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def self_check(data: bytes) -> tuple[int, int]:
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry too large: {len(data)} bytes > {MAX_BYTES}")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry is not a PNG file")
    if data[12:16] != b"IHDR":
        raise SystemExit("entry PNG has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(f"entry too large: {width}x{height} > {MAX_DIM}x{MAX_DIM}")
    return width, height


def main() -> None:
    data = SOURCE.read_bytes()
    width, height = self_check(data)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    written = OUTPUT.read_bytes()
    if written != data:
        raise SystemExit("output bytes differ from source")
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {OUTPUT} ({width}x{height}, {len(written)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
