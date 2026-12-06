"""Entry for make.fun bounty "Sum up 6 December's world news in one image".

Writes one image to /output/entry.png by default. No network access.
Deterministic: the program only copies the bundled image file, so
repeated runs write identical bytes.

The output path can be changed without editing the code:
  - CLI argument:  python3 main.py --output /tmp/entry.png
  - environment:   OUTPUT_PATH=/tmp/entry.png python3 main.py
The CLI argument wins over the environment variable, which wins over
the default /output/entry.png.
"""

import argparse
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image.png")
DEFAULT_OUTPUT = "/output/entry.png"


def resolve_output(cli_output):
    """Pick the output path: CLI argument, then OUTPUT_PATH, then default."""
    if cli_output:
        return cli_output
    return os.environ.get("OUTPUT_PATH") or DEFAULT_OUTPUT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=None,
        help="where to write the image (default: $OUTPUT_PATH or /output/entry.png)",
    )
    args = parser.parse_args()
    output = resolve_output(args.output)
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SOURCE, output)


if __name__ == "__main__":
    main()
