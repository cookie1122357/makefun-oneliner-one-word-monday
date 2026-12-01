#!/usr/bin/env python3
"""Entry for make.fun: One Word Monday.

Writes exactly one word summing up Monday to /output/entry.txt.
"""

import os

ENTRY = "unskippable"


def main():
    # The gate allows 1 to 16 characters and exactly one word.
    assert 1 <= len(ENTRY) <= 16 and len(ENTRY.split()) == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
