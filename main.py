#!/usr/bin/env python3
"""Best Excuse Wins — writes one short excuse line to /output/entry.txt.

Entry (final): finished at 11:58, then forty minutes renaming it 'final'.
Naming the rename target turns a generic habit into one specific,
sayable confession — the sharp turn lands on a single quoted word.
Python 3.13, standard library only.
"""

import os

ENTRY = "I finished it at 11:58, then spent forty minutes renaming it 'final'."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
