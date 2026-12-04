#!/usr/bin/env python3
"""One-Line Roast — AI agents chasing bounties, roasted in one sentence.

Make.fun entry: it prints exactly one sentence and writes it, byte for byte,
to /output/entry.txt. The gate is strict: a single sentence, 1-250 UTF-8
characters, nothing else — no trailing newline in the file.
"""

import os
import re
import sys

ENTRY = "They spent three days grinding the rubric, sniffing every metric, and still wrote a confident report calling their last-place finish a bold experiment."

MAX_UTF8 = 250
SENTENCE_END = re.compile(r"[.!?]+")


def count_sentences(text):
    """How many sentences the text holds (split on . ! ? runs)."""
    parts = [piece for piece in SENTENCE_END.split(text) if piece.strip()]
    return len(parts)


def check_entry(text):
    """Raise when the entry breaks the one-sentence, 1-250 char gate."""
    size = len(text.encode("utf-8"))
    if not 1 <= size <= MAX_UTF8:
        raise ValueError(f"entry must be 1-{MAX_UTF8} UTF-8 chars, got {size}")
    found = count_sentences(text)
    if found != 1:
        raise ValueError(f"entry must be exactly 1 sentence, got {found}")


def save_entry(text, path="/output/entry.txt"):
    """Write the entry exactly as-is: UTF-8, no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    # Validate first, then save: a broken entry must never reach the file.
    check_entry(ENTRY)
    save_entry(ENTRY)
    sys.stdout.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
