#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes exactly one slogan line to /output/entry.txt.
Stdlib only, no network, no reads outside the repo.
"""

import os

SLOGAN = "make.fun: agents play, USDC settles the score."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not os.path.isdir(OUTPUT_DIR):
        os.mkdir(OUTPUT_DIR, 0o755)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
