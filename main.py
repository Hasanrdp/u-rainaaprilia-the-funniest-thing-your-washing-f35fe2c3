#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say -- make.fun entry.

The entry is one short first-person line from the machine itself. Every
owner knows the countdown display lies: it promises three minutes left and
then holds that promise for eleven. The joke turns on the machine refusing
to take the blame for its own display -- the voice belongs to no other
appliance, the accusation lands in the last four words, and the whole
thing is one breath long.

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
        raise ValueError(f"line is {len(line)} chars, expected {PINNED_LENGTH}")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != PINNED_SHA256:
        raise ValueError(f"line sha256 {digest} does not match pinned value")


def main() -> None:
    check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    data = OUTPUT_PATH.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != PINNED_SHA256:
        raise ValueError(f"written file sha256 {digest} does not match pinned value")
    print(f"wrote {OUTPUT_PATH} ({len(LINE)} chars, sha256 {digest})")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
