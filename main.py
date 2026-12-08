#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — entry program (pure stdlib).

Writes a single line, at most 199 characters: the one-line performance
review the houseplant would write about its caretaker, in the plant's own
voice — honest about the watering, the light and the neglect.

The line (154 characters):
    Performance review of my human: waters me like an apology — late, and
    never quite enough. The window light, though? Five stars. I stay alive
    out of spite.
"""

import os

LINE = (
    "Performance review of my human: waters me like an apology — late, and "
    "never quite enough. The window light, though? Five stars. I stay alive "
    "out of spite."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
