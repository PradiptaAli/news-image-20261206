#!/usr/bin/env python3
"""Sum up 6 December 2026 world news in one image.

Entry program: copy the bundled front-page image to /output/entry.png.
Standard library only, no network, deterministic: the same input
always produces the same output bytes.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image.png")
OUTPUT = "/output/entry.png"


def main():
    if not os.path.isfile(SOURCE):
        print("image.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    with open(OUTPUT, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    size = os.path.getsize(OUTPUT)
    print(f"Wrote {OUTPUT} ({size} bytes, sha256={digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
