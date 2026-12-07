#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes the single worst sentence a reviewer could write in a code review:
one line, standing on its own. The competition asks the program to put
one text in /output/entry.txt (RULES.txt: "Your program writes one text
to `/output/entry.txt`"), and the judge then compares entries two at a time.
"""

import os

LINE = "LGTM: 2,000 lines changed, 0 tests added, commit message just says 'fixed stuff.' The stuff is fixed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
