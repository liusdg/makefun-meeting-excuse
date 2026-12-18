#!/usr/bin/env python3
"""Entry: The Funniest Excuse for Missing a Meeting.

A tiny program that writes one original one-line excuse to the output file.
The line is a single English sentence of at most 20 words.
"""
import os

LINE = (
    "My calendar reminded me of the meeting, then apologized "
    "and deleted itself out of embarrassment."
)

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the finished excuse as one clean sentence."""
    return LINE.strip()


def word_count():
    """Number of words, for the 20-word cap."""
    return len(compose_line().split())


def is_single_sentence():
    """One English sentence: no full stop before the final one."""
    text = compose_line()
    return text.count('.') == 1 and text.endswith('.')


def within_cap():
    """Keep the excuse inside the 20-word limit."""
    return word_count() <= 20


def main():
    assert is_single_sentence() and within_cap(), 'excuse must be one sentence under 20 words'
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as fh:
        fh.write(compose_line() + "\n")


if __name__ == "__main__":
    main()
