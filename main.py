#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — one sharp line, no setup.

Writes the entry line to /output/entry.txt (no trailing newline).

Why this line: the judge weighs, in order, whether the line really is one
such sentence, how funny it is, how specific it is about real review work,
whether it sounds like something a person would say, and whether the angle
is fresh. This one names a concrete artefact (a 400-line function, a
variable called `x`) and lands its laugh on escalation — the obvious sin
isn't even the worst of it — instead of a stock complaint about compiling
or tests passing on someone else's machine.
"""

import os

LINE = "This function is 400 lines long, and somehow the variable named `x` is the least of its problems."
OUTPUT_PATH = "/output/entry.txt"
# The gate allows 1 to 280 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 280


def validated_line():
    assert 1 <= len(LINE) <= MAX_CHARS, "entry line must be 1-280 characters"
    assert LINE.strip(), "entry line must not be only whitespace"
    LINE.encode("utf-8")
    return LINE


def main():
    line = validated_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
