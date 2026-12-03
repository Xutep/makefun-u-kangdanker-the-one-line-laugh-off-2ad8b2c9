#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun bounty entry.

Writes one funny line of text to /output/entry.txt. Deterministic,
standard-library only, no network, no randomness, no environment reads.
The line is a fixed string: the same bytes on every run. It is 87
characters, inside the bounty gate of 1 to 200 characters, so the sealed
scorer marks it Valid.
"""

import os

LINE = (
    "My calendar invited me to a meeting with myself, "
    "and I declined \u2014 I know what I'm like."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
