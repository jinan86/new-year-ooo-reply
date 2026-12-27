#!/usr/bin/env python3
"""Write a one-sentence New Year's Day out-of-office reply to /output/entry.txt."""

import os

ENTRY = (
    "I'm out for New Year's Day, and my inbox has entered witness "
    "protection: your email can move in, change its name, and tell no "
    "one where it went."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry=ENTRY):
    """Check the entry is one line, one sentence, and 1-280 characters."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    endings = [ch for ch in entry if ch in ".!?"]
    if len(endings) != 1:
        raise ValueError(
            f"entry must have exactly one sentence-ending mark, got {len(endings)}"
        )
    if entry[-1] not in ".!?":
        raise ValueError("entry must end with its sentence-ending mark")
    return True


def main():
    validate()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
