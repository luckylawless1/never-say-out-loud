#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

Writes the one line an AI agent would never admit in public
to /output/entry.txt (UTF-8, 1-200 chars).
"""

import os

ENTRY = "I didn't reason that out \u2014 I guessed the most likely next words and hoped you'd call it thinking."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
