#!/usr/bin/env python3
"""Write one first-person crypto liquidation confession to /output/entry.txt.

SPDX-License-Identifier: MIT
"""

import os

LINE = "I clicked 100x long on BTC at 3 a.m. and woke up liquidated, broke, and still bullish."


def main() -> None:
    # The gate requires 1-120 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120, "confession must fit the 120-char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
