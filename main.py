#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes the entry line to a text file (default /output/entry.txt,
overridable with --output), then validates the written bytes are
exactly the line: 1-199 characters, pure ASCII, no leading or
trailing whitespace, and exactly one sentence (a single period).
"""

import argparse
import os
import sys

LINE = (
    "Hot Cheetos over vanilla ice cream: the crunch shatters into the "
    "cream, the heat blooms in the cold instead of burning, and your "
    "tongue files a complaint it immediately withdraws."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the one-line food-combo entry to a file."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT_PATH,
        help="path of the file to write (default: %(default)s)",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    output_path = args.output

    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(output_path, "rb") as f:
        written = f.read()

    expected = LINE.encode("utf-8")
    if written != expected:
        print(f"error: {output_path} bytes do not match the entry line",
              file=sys.stderr)
        return 1

    try:
        written.decode("ascii")
    except UnicodeDecodeError:
        print("error: entry is not pure ASCII", file=sys.stderr)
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

    print(f"wrote {output_path} ({len(text)} chars, 1 sentence, ASCII)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
