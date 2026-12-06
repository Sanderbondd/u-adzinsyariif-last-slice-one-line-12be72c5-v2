#!/usr/bin/env python3
"""Last Slice, One Line — make.fun bounty entry.

Writes one line, in the voice of the last slice of pizza nobody took,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
Python 3 stdlib only, no network, deterministic.
"""

import os
import sys

ENTRY = "The fridge light has come on six times tonight, and not once was it for me \u2014 it was for the milk."


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} characters, outside the 1-140 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote entry.txt ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
