"""The Robot Vacuum's Funniest Excuse — make.fun bounty entry.

Writes one line, at most 120 characters, in which a robot vacuum
explains why it missed a spot, to /output/entry.txt (no trailing
newline).
"""

import os

ENTRY = (
    "I missed that spot because my suction took one look at the rug, "
    "filed a complaint, and went on strike."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
