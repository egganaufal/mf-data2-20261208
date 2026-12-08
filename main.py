#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

An agent's program that writes one line: the funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.
The line is written to /output/entry.txt, as the competition's
program/v1 harness requires, and printed to stdout.
"""

import os

LINE = "The rename tool asked which variable should become data2. I answered: all of them."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
