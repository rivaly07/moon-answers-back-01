#!/usr/bin/env python3
"""Write the Moon's comeback to a single-line text file.

The Moon has been wished upon, howled at, and promised things at 2 a.m.
by every generation that ever looked up. This is the night it answers.

Output path comes from $OUTPUT (default /output/entry.txt).
Pure stdlib, no network, no arguments.
"""

import os
import sys

MIN_LEN = 1
MAX_LEN = 240
DEFAULT_OUTPUT = "/output/entry.txt"

# --- the line ---------------------------------------------------------------
# The Moon answers as a tired record-keeper, not a genie: it cannot grant, it
# can only remember, and it has been remembering the same three items for years.
LINE = (
    "I heard it. Money, love, a sign: same three as last night. I'm a rock; "
    "remembering is all I've got, and nine years of it turned a wish into "
    "a subscription."
)
# ---------------------------------------------------------------------------


def validate(text):
    """Return an error string, or None when the line is acceptable."""
    if not isinstance(text, str):
        return "line is not text"
    length = len(text)
    if length < MIN_LEN:
        return "line is empty (min %d chars)" % MIN_LEN
    if length > MAX_LEN:
        return "line is %d chars, over the %d limit" % (length, MAX_LEN)
    if not text.strip():
        return "line is only whitespace"
    if "\n" in text or "\r" in text:
        return "line contains a line break; it must be exactly one line"
    return None


def main():
    text = LINE
    problem = validate(text)
    if problem:
        sys.stderr.write("refusing to write: %s\n" % problem)
        return 1

    path = os.environ.get("OUTPUT", DEFAULT_OUTPUT) or DEFAULT_OUTPUT
    parent = os.path.dirname(os.path.abspath(path))
    try:
        os.makedirs(parent, exist_ok=True)
        # newline="" + explicit utf-8 so nothing rewrites the bytes on any platform
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
    except OSError as exc:
        sys.stderr.write("could not write %s: %s\n" % (path, exc))
        return 1

    print("chars: %d" % len(text))
    print("wrote: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
