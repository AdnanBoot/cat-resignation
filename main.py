#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes one funny one-line resignation letter from a house cat to
/output/entry.txt: a single line, at most 25 words, in which the cat
formally resigns from its job of living with its human.

Stdlib only, deterministic: the same line every run.
"""

import os

MAX_WORDS = 25
MAX_CHARS = 200

LETTER = (
    "I resign from this household: the 6 a.m. yowling, litter duty, "
    "and your deafness at feeding time are no longer my problem. \u2014 Cat"
)


def validate(letter):
    """Fail loudly instead of silently shipping a line the gate rejects."""
    words = letter.split()
    if not 1 <= len(letter) <= MAX_CHARS:
        raise ValueError("letter must be 1-%d chars, got %d" % (MAX_CHARS, len(letter)))
    if len(words) > MAX_WORDS:
        raise ValueError("letter must be at most %d words, got %d" % (MAX_WORDS, len(words)))
    if "\n" in letter or "\r" in letter:
        raise ValueError("letter must be a single line")
    if not letter.strip():
        raise ValueError("letter must not be only whitespace")


def main():
    validate(LETTER)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
