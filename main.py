#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Drops the chosen roast line into /output/entry.txt.
"""

import os

ROAST = "This repo's utils folder imports itself, the linter gave up in 2022, and the only test still passing is the one asserting nothing works."


def run():
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    dest = os.path.join(target_dir, "entry.txt")
    staging = dest + ".tmp"
    with open(staging, "w", encoding="utf-8") as handle:
        handle.write(ROAST + "\n")
    os.chmod(staging, 0o644)
    os.replace(staging, dest)


if __name__ == "__main__":
    run()
