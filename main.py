#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line of text (1-120 characters, UTF-8) to
/output/entry.txt. Deterministic, pure stdlib, no network, no secrets.

The excuse: one concrete scene (a cat on a laptop), one concrete number
(43 heart emojis), one twist landing on a named human (the boss) — and
on the speaker, apologising for the apology.
"""

import os

ENTRY = (
    "Sorry I'm late. My cat sat on my laptop and sent my boss "
    "43 heart emojis \u2014 I spent an hour apologising for the apology."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def validate_entry(text: str) -> None:
    """One line, 1-120 characters, no embedded newline."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry as a single UTF-8 line with a trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
