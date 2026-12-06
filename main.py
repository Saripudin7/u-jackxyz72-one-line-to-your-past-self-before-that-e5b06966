#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Line to Your Past Self Before That Trade.

Writes exactly one line - the warning to send back to yourself
moments before that one trade - to /output/entry.txt (or
$MAKEFUN_OUTPUT/entry.txt).
"""

import os
import sys

ENTRY = "Bray, jangan beli koin itu \u2014 3,5 juta lo bakal jadi debu seminggu lagi, jual sekarang dan beli Solana."

MAX_CHARS = 280


def validate(line: str) -> None:
    """Gate: UTF-8 text of 1 to 280 characters, not only whitespace, one line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
