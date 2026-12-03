#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one excuse line (123 chars, under the 140-char cap) to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to $OUT_DIR). The line:
a WiFi router, drowning under 47 devices, drops the connection during
its owner's job interview to take a union-mandated nap. One scene
(the interview) + two concrete numbers (47 devices, 4K) + a twist
that changes the consequence (the drop is deliberate self-care, not
a failure) — non-template, one quirk + one punch, first-person router
voice, no reboot/microwave/ISP cliche.
"""

import os
import sys

LINE = (
    "Forty-seven devices, one of me, and you picked the job interview "
    "to ask for 4K \u2014 so I dropped you for a union-mandated nap."
)

MAX_CHARS = 140


def validate(text):
    """The gate: 1 to 140 UTF-8 chars, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False
    return True


def is_single_line(text):
    """The entry is one line: no newline, no trailing whitespace.

    The gate counts characters, so a trailing newline would both waste
    a char and break the one-line shape the judge reads.
    """
    if "\n" in text or "\r" in text:
        return False
    if text != text.rstrip():
        return False
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR/OUT_DIR is not set", file=sys.stderr)
        return 1
    if not validate(LINE):
        print("line fails the 1-140 char gate", file=sys.stderr)
        return 1
    if not is_single_line(LINE):
        print("line is not a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
