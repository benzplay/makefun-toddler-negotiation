#!/usr/bin/env python3
"""Write a toddler's one-line negotiation."""

from pathlib import Path

ENTRY = "Peas are yucky balls, Mama, I eat ONE brave bite, you pay TWO stories, deal?"
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Check the bounty gate: one line, at most 120 characters."""
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not be blank or padded")
    if not 1 <= len(entry) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be exactly one line")
    if "  " in entry or any(ord(char) < 32 for char in entry):
        raise ValueError("entry must use single spaces and printable text")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
