#!/usr/bin/env python3
"""Write one dinner-table argument line to /output/entry.txt.

The entry is a single sentence stating an unpopular food opinion,
short enough to land out loud before anyone can interrupt.
"""

import os

LINE = (
    "Cold pizza is better than hot pizza, and the only reason "
    "anyone reheats it is to pretend they have standards."
)


def main():
    # Keep the entry inside the sealed gate: 1-180 chars, one line.
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
