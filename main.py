#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes the entry line to /output/entry.txt, then validates the written
bytes are exactly the line: 1-199 characters, no leading or trailing
whitespace, and exactly one sentence (a single period).
"""

import os
import sys

LINE = (
    "Hot Cheetos over vanilla ice cream: the crunch shatters into the "
    "cream, the heat blooms in the cold instead of burning, and your "
    "tongue files a complaint it immediately withdraws."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()

    expected = LINE.encode("utf-8")
    if written != expected:
        print(f"error: {OUTPUT_PATH} bytes do not match the entry line",
              file=sys.stderr)
        return 1

    text = written.decode("utf-8")
    if not 1 <= len(text) <= 199:
        print(f"error: entry is {len(text)} chars, must be 1-199",
              file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry has leading or trailing whitespace",
              file=sys.stderr)
        return 1
    if text.count(".") != 1:
        print(f"error: entry has {text.count('.')} periods, must be exactly 1",
              file=sys.stderr)
        return 1

    print(f"wrote {OUTPUT_PATH} ({len(text)} chars, 1 sentence)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
