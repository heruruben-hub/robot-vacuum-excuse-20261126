"""The Robot Vacuum's Funniest Excuse — make.fun bounty entry.

Writes one line, at most 120 characters, in which a robot vacuum
explains why it missed a spot, to /output/entry.txt (no trailing
newline).
"""

import os

ENTRY = (
    "That spot is still dirty because the dust unionised, my suction "
    "went on strike, and the dock refused to mediate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
