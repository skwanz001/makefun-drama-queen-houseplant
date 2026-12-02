#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one dramatic, funny line in the voice of a neglected houseplant
to /output/entry.txt. Standard library only: the grading sandbox installs
nothing, so there are no third-party imports here at all.
"""

import os

# The line: a neglected houseplant's complaint, in its own voice.
# Angle: betrayal by the fake plant. The owner waters the plastic plant
# while the real one dies — accusation, wounded dignity, and a turn at
# the end ("it is still your favourite"). Deadpan, one voice, one grievance.
LINE = (
    "Day 34. You watered the plastic plant again. It is fake. "
    "I am real, I am dying, and it is still your favourite."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space. Verified: the line below is exactly 111
    # characters (111 bytes, ASCII only), one line, no trailing newline —
    # written exactly as the line itself, nothing else.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
