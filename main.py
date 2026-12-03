#!/usr/bin/env python3
"""Last Words at One Percent — entry writer.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt (and prints it to stdout).
"""

import os

ENTRY = "I held 1% for three whole minutes while you scrolled — tell the charger I did my best, and that you never even looked up."

MAX_CHARS = 200


def validate_entry(text: str) -> None:
    """Guard the gate: 1-200 chars, one line, no stray whitespace or control chars.

    Mirrors the sealed scorer (UTF-8 text, 1 to 200 characters, not only
    whitespace) so a bad entry fails loudly here instead of at grading.
    """
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        raise SystemExit("entry must not contain control characters")
    if "\n" in text or "\r" in text or "\t" in text:
        raise SystemExit("entry must be a single line with no tabs")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
