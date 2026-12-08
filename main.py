#!/usr/bin/env python3
"""SPLITZ - One-Line Memecoin Pitch entry.

Writes one invented memecoin name plus a one-sentence straight-faced pitch
to /output/entry.txt. Stdlib only.
"""

import os

ENTRY = "SPLITZ: the memecoin that splits the bill evenly, including Dave, who only ordered water."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
