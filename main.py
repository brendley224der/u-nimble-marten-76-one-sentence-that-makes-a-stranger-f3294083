#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Pure stdlib, deterministic: writes a single fixed sentence to
/output/entry.txt. No network, no randomness, no input files.
"""
import os

SENTENCE = (
    "I hope the rest of your day is as unexpectedly lovely as a stranger "
    "stopping you just to say: you look like good news."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
