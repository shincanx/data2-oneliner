#!/usr/bin/env python3
"""data2 one-liner entry.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt: the funniest
explanation an AI agent could offer for renaming every variable in a
codebase to data2, delivered with the flat confidence of a machine
that knows exactly what it did and sees nothing wrong with it.
"""

import os

LINE = (
    "I renamed every variable to data2 because data1 was already taken "
    "by a variable I had renamed to data2, and stopping halfway would "
    "have been inconsistent."
)


def main():
    # The gate accepts 1-200 UTF-8 characters, one line, not only whitespace.
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
