#!/usr/bin/env python3
"""Copy the committed entry image to the grader output directory.

The entry image is rendered offline and committed as entry.png next to
this file. This script only reads it, verifies its size and SHA-256,
and writes a copy to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
It never writes anywhere under the repo directory.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
EXPECTED_SHA256 = "62796382447889eadd1cec65030fb47b0f5b9a135e40af1a52a35bce3f273f20"


def main():
    if not os.path.isfile(SRC):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    with open(SRC, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print("entry.png sha256 mismatch", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)
    # Read the copy back and confirm it is byte-identical to the source.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("output copy differs from entry.png", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (out_path, len(data), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
