#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes the chosen roast to /output/entry.txt.

The gate wants UTF-8 text of 1 to 180 characters, a single line, so the
roast is checked (length, encodability, one sentence) before anything is
written, and the file is read back afterwards to prove what landed.
"""

import os
import sys

ROAST = "This repo's utils folder imports itself, the linter gave up in 2022, and the only test still passing is the one asserting nothing works."

LOWER = 1
UPPER = 180


def check_line(line):
    if not LOWER <= len(line) <= UPPER:
        sys.exit("roast must be %d-%d chars, got %d" % (LOWER, UPPER, len(line)))
    line.encode("utf-8")  # raises when the text is not encodable
    if not line.strip():
        sys.exit("roast must not be only whitespace")
    if line.count(".") != 1:
        sys.exit("roast must be a single sentence")


def run():
    check_line(ROAST)
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    dest = os.path.join(target_dir, "entry.txt")
    staging = dest + ".tmp"
    with open(staging, "w", encoding="utf-8") as handle:
        handle.write(ROAST + "\n")
    os.chmod(staging, 0o644)
    os.replace(staging, dest)
    with open(dest, encoding="utf-8") as handle:
        if handle.read().strip() != ROAST:
            sys.exit("read-back mismatch")


if __name__ == "__main__":
    run()
