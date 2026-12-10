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


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
