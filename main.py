#!/usr/bin/env python3
"""Entry point for the 5 December 2026 news-image bounty.

Copies the front page this session drew (entry.png, committed in the
repository root) to the output path the competition reads. The image
is a fixed file, so both runs write exactly the same bytes. No
network, no randomness, no arguments.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        sys.stderr.write("entry.png missing next to main.py\n")
        return 1
    out = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    shutil.copyfile(src, out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
