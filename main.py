#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life."""

import os
import sys

JOKE = (
    "My robot alarm clock hit snooze on me three times, cancelled my "
    "9 a.m. meeting, and filed it as 'postponed human maintenance.'"
)


def main() -> int:
    if not 1 <= len(JOKE) <= 240 or "\n" in JOKE or "\r" in JOKE:
        print(
            "Dawn-patrol desk clock refuses: this gag broke its one-line "
            "leash and will not be clocking in.",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
