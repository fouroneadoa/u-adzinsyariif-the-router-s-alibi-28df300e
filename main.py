#!/usr/bin/env python3
"""The Router's Alibi.

Writes a single-line excuse from an overworked WiFi router to entry.txt
inside the output directory given by MAKEFUN_OUTPUT_DIR (or OUT_DIR).
"""

import os
import sys

LINE = "Forty-seven devices, one of me, and you picked the job interview to ask for 4K \u2014 so I dropped you for a union-mandated nap."

MAX_CHARS = 140


def validate(text):
    """Return True only for a non-blank string of 1..MAX_CHARS characters."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    return 1 <= len(text) <= MAX_CHARS


def is_single_line(text):
    """Return True only if text has no newline and no trailing whitespace."""
    if not isinstance(text, str):
        return False
    if "\n" in text or "\r" in text:
        return False
    return text == text.rstrip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("error: no output directory (set MAKEFUN_OUTPUT_DIR)", file=sys.stderr)
        return 1
    if not validate(LINE) or not is_single_line(LINE):
        print("error: entry line failed validation", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
