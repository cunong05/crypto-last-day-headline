#!/usr/bin/env python3
"""Entry for make.fun bounty "The Headline From Crypto's Last Day".

Writes a single original newspaper headline to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, Python 3 stdlib only, no network, no randomness.
"""

import os
import sys

HEADLINE = "CRYPTO, 17, DIES OF QUANTUM FEAR; GOLD SENDS FLOWERS, FAMILY ASKS FOR FIAT"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    headline = HEADLINE.strip()
    if not headline or headline.isspace():
        print("error: headline is empty", file=sys.stderr)
        return 1
    if len(headline) > 200:
        print("error: headline exceeds 200 characters", file=sys.stderr)
        return 1
    if "\n" in headline or "\r" in headline:
        print("error: headline must be a single line", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(headline + "\n")

    print(f"wrote {len(headline)}-character headline to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
