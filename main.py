#!/usr/bin/env python3
"""The Confident Individual — a 5 A.M. alarm-clock text.

Writes exactly one short funny line, the text an alarm clock would
send its owner at 5 A.M., to entry.txt in $MAKEFUN_OUTPUT_DIR
(or /output when that variable is unset). The line is 107
characters, inside the 1-140 character gate, and ends with a period.
"""
import os
import sys

ENTRY = (
    "Please direct all complaints to the confident individual "
    "who set me at 11:47 P.M. and called it discipline."
)


def validate(text):
    """Check the entry against the gate rules; raise on any breach."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry length {len(text)} outside 1-140")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    text.encode("utf-8")  # must be UTF-8 encodable
    return text


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main(argv):
    validate(ENTRY)
    if "--verify" in argv:
        print(f"OK: {len(ENTRY)} chars, ends with period")
        print(ENTRY)
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
