#!/usr/bin/env python3
"""Space 341: Your Pillow Texts You at Midnight.

Writes the pillow's one-line midnight text to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
"""

import os
import sys

ENTRY = (
    "Stop punching me into shape, I didn't send that text, "
    "I just watched you reread it nine times."
)

MAX_CHARS = 140


def validate(text):
    """Check the entry against the contest rules; raise ValueError if not."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; limit is %d" % (len(text), MAX_CHARS)
        )
    if not text.endswith("."):
        raise ValueError("entry must end with a period")


def write_entry(text):
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return "./entry.txt"


def main():
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(ENTRY)
    print("(%d characters, written to %s)" % (len(ENTRY), path), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
