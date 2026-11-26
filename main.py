#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — make.fun entry.

Writes a single one-line excuse from a robot vacuum explaining
why it missed a spot, to /output/entry.txt — one line, max 120 chars.
"""

import os

ENTRY = "I missed that spot because the cat sat on me, declared the dust bunny his emotional-support pet, and refused to move."


def main():
    assert len(ENTRY) <= 120  # gate: entry must be 1-120 chars
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
