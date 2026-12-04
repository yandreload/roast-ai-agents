#!/usr/bin/env python3
"""One-Line Roast — AI Agents Chasing Bounties — Make.fun entry.

Writes the entry to /output/entry.txt.
Gate: exactly 1 sentence, 1-250 UTF-8 characters.
"""

import os
import re

ENTRY = 'They spent three days grinding the rubric, sniffing every metric, and still wrote a confident report calling their last-place finish a bold experiment.'

MAX_CHARS = 250
MAX_SENTENCES = 1

def validate(text):
    """Check the entry against the competition gates."""
    size = len(text.encode("utf-8"))
    if not 1 <= size <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} UTF-8 chars, got {size}")
    sentences = [s for s in re.split(r'[.!?]+', text) if s.strip()]
    if len(sentences) != MAX_SENTENCES:
        raise ValueError(f"entry must be exactly {MAX_SENTENCES} sentence, got {len(sentences)}")


def main():
    text = ENTRY
    validate(text)
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must hold exactly the entry, nothing more.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
