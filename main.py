"""Rejected Olympic Sports — make.fun entry (program/v1).

Writes exactly one funny line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The line is a made-up Olympic event the
Games turned down: Synchronized Napping — four athletes nap in perfect
unison, snoring earns points, drooling costs them.

The line is 101 characters, pure ASCII, a single line with no
trailing newline, so it sits comfortably inside the sealed gate
(1-200 characters, not only whitespace).

Only the standard library (os, sys) is used. No network, no secrets,
no files outside the repository are read.
"""

import os
import sys

ENTRY = (
    "Synchronized Napping: four athletes nap in perfect unison; "
    "snoring earns points, drooling costs them."
)

MAX_CHARS = 200


def validate_entry(text):
    """Return text unchanged if it satisfies the sealed gate.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace. This validator additionally rejects non-ASCII text,
    newlines and other control characters, and leading/trailing
    whitespace, so a padded line can never slip through.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 characters")
    if not text.isascii():
        raise ValueError("entry must be ASCII")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # MAKEFUN_OUTPUT_DIR names a directory; a value ending in
    # entry.txt is treated as the file itself.
    if out_dir.endswith("entry.txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError as exc:
        print("cannot write entry: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
