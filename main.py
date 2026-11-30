#!/usr/bin/env python3
"""Washing machine, first person: the funniest thing it would say.

The entry is a single first-person line from the machine, 98 characters.
Every washing machine owner knows the countdown display lies: it promises
three minutes left and then holds that promise for eleven. The joke turns
on the machine refusing to take the blame for its own display -- the voice
belongs to no other appliance, the accusation lands in the last four words,
and the whole thing is one breath long.

The program is fully deterministic. It writes the line, and only the line,
to /output/entry.txt. Before writing, it checks the line against the pinned
character count and SHA-256 below, so a stray edit fails loudly instead of
grading a different line.
"""

import hashlib
import sys
from pathlib import Path

LINE = "My timer says three minutes left. It has said three minutes for eleven minutes. I am not the liar."

PINNED_LENGTH = 98
PINNED_SHA256 = "531f29f37faecdaffceb0f9179c237c0c31c504561c1bc2b44f736ba62c29f70"
OUTPUT_PATH = Path("/output/entry.txt")


def check(line: str) -> None:
    """Refuse to write anything unless the line is exactly the pinned one."""
    if len(line) != PINNED_LENGTH:
        raise SystemExit(
            f"line is {len(line)} characters, expected {PINNED_LENGTH}"
        )
    if len(line) > 120:
        raise SystemExit("line exceeds the 120 character limit")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != PINNED_SHA256:
        raise SystemExit(f"line sha256 {digest} does not match the pinned value")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line with no surrounding whitespace")


def main() -> int:
    check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8", newline="")
    print(f"wrote {OUTPUT_PATH} ({len(LINE)} chars, sha256 {PINNED_SHA256})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
