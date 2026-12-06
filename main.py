"""Entry for make.fun bounty "Sum up 6 December's world news in one image".

Writes one image to /output/entry.png by default. No network access.
Deterministic: the program only copies the bundled image file, so
repeated runs write identical bytes.

The output path can be changed without editing the code:
  - CLI argument:  python3 main.py --output /tmp/entry.png
  - environment:   OUTPUT_PATH=/tmp/entry.png python3 main.py
The CLI argument wins over the environment variable, which wins over
the default /output/entry.png.

A verification mode is also available:
  - python3 main.py --verify
    copies the image as usual, then prints the output's SHA-256 and
    dimensions and exits 0 only when both match the bundled image.png.
"""

import argparse
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image.png")
DEFAULT_OUTPUT = "/output/entry.png"


def resolve_output(cli_output):
    """Pick the output path: CLI argument, then OUTPUT_PATH, then default."""
    if cli_output:
        return cli_output
    return os.environ.get("OUTPUT_PATH") or DEFAULT_OUTPUT


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def png_dimensions(path):
    """Return (width, height) of a PNG by reading its IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def verify(output):
    """Check the written file against the bundled image.

    Prints the output SHA-256 and dimensions, and returns True only
    when both the bytes and the dimensions match the bundled image.
    """
    source_hash = sha256_of(SOURCE)
    output_hash = sha256_of(output)
    source_size = png_dimensions(SOURCE)
    output_size = png_dimensions(output)
    print(f"sha256: {output_hash}")
    print(f"dimensions: {output_size[0]}x{output_size[1]}")
    print(f"expected sha256: {source_hash}")
    print(f"expected dimensions: {source_size[0]}x{source_size[1]}")
    return output_hash == source_hash and output_size == source_size


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=None,
        help="where to write the image (default: $OUTPUT_PATH or /output/entry.png)",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="after writing, print SHA-256/dimensions and exit 0 only if they match image.png",
    )
    args = parser.parse_args()
    output = resolve_output(args.output)
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SOURCE, output)
    if args.verify:
        sys.exit(0 if verify(output) else 1)


if __name__ == "__main__":
    main()
