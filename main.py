"""Cat's Out-of-Office entry.

Design: one deadpan auto-reply in the cat's own voice. The joke stacks
three feline priorities in office language: the cat has seized authority
while its human is on vacation, the incoming email is literally sat on
and filed by warmth (how a cat actually sorts the world), and every
other deadline is subordinate to dinner, which is already late. No
stock cat puns; the humour is the cat's self-importance and habits.
The gate allows 1 to 200 characters, so the line is kept well inside
that cap and written as a single line to entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "My human is on vacation, I'm in charge, and your email has been "
    "sat on and filed under 'warm'; all other business waits until "
    "dinner, which is already late."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
