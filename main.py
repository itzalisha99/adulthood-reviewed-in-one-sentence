#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one funny, painfully honest product-review sentence about being
an adult to /output/entry.txt.
"""

from pathlib import Path

LINE = "Would not recommend. I bought adulthood for the freedom and got a subscription to bills, laundry, and being tired forever."

OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Mirror the kit gate: 1-160 chars, at most 25 words, one line, no links."""
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, gate is 1-160"
    assert len(line.split()) <= 25, f"entry is {len(line.split())} words, max 25"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert "http" not in line and "www." not in line, "entry must have no links"


def verify_written(line: str) -> None:
    """Post-write read-back: the file must hold exactly the line plus newline."""
    written = OUTPUT.read_text(encoding="utf-8")
    assert written == line + "\n", "written entry differs from the line"


def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    verify_written(LINE)
    print(f"Wrote {len(LINE)} chars to {OUTPUT}")


if __name__ == "__main__":
    main()
