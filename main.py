#!/usr/bin/env python3
"""Last Words at One Percent (make.fun program/v1).

Writes one line of last words from a phone battery at 1% to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Gate: UTF-8 text, 1-200 characters, a single line, not blank.
Pure stdlib, no input, no network, no clock, no randomness:
two runs write byte-identical entry.txt files.
Run: python3 main.py
"""

import os
import sys

# The line itself, revised in-session. The battery confesses it has
# been lying about 1% to buy its owner time, then signs off petty:
# short sentences, like a dying speech running out of breath.
# "twenty minutes" is the painfully true bit — every phone lingers
# at 1% far longer than 1% should last.
LINE = (
    "1%. I've been at 1% for twenty minutes. I lied so you could "
    "finish the video. You're welcome. Goodbye."
)


def output_dir() -> str:
    """Where the entry goes: the grader's output dir, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_line(line: str) -> str:
    """Check the line against the gate; return it cleaned."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry line is {len(text)} chars, gate wants 1-200")
    return text


def main() -> int:
    text = validate_line(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    # Read it back: the file the grader scores must be exactly the
    # validated line, one trailing newline and nothing else.
    with open(target, "r", encoding="utf-8") as fh:
        if fh.read() != text + "\n":
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    print(f"wrote {target} ({len(text)} chars)")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
