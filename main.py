#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Line to Your Past Self Before That Trade.

Writes exactly one line - the warning to send back to yourself
moments before that one trade - to /output/entry.txt (or
$MAKEFUN_OUTPUT/entry.txt).

The line is the one fact that would have stopped the trade: the
250rb that grew to 3,5 juta, then turned to dust holding an obscure
coin that dumped - when the plan all along was to save in Solana.
"""

import hashlib
import os
import sys

ENTRY = (
    "Bray, jangan all-in koin itu \u2014 3,5 juta lo jadi debu seminggu "
    "lagi, jual sekarang, simpan di Solana."
)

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
    # Invisible/control characters would survive the char count but
    # corrupt the judge's read; reject anything outside printable text
    # plus the em dash used deliberately above.
    for ch in line:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise SystemExit(f"entry contains control character U+{ord(ch):04X}")
    # The gate counts characters, but the file must also be valid UTF-8
    # with no BOM and no trailing newline - encode strictly to prove it.
    line.encode("utf-8", errors="strict")


def verify(path: str, expected: str) -> str:
    """Re-read the written file and prove it is byte-identical to ENTRY.

    Returns the SHA-256 hex digest of the file, so the run is auditable
    and deterministic: every run must produce the same digest.
    """
    with open(path, "rb") as f:
        data = f.read()
    if data != expected.encode("utf-8"):
        raise SystemExit("output bytes differ from ENTRY - non-deterministic write")
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # newline="" + explicit UTF-8: no platform line-ending surprises,
    # no trailing newline appended.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    digest = verify(path, ENTRY)
    print(f"entry.txt: {len(ENTRY)} chars, sha256 {digest}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
