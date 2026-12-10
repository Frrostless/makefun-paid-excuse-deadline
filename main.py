#!/usr/bin/env python3
"""Excuse Me, I Missed the Deadline entry: one excuse line.

The brief rewards a one-line excuse for missing a work deadline that
reads instantly as such, turns in its last few words, could be said
out loud in an office, wastes no words, and sticks in the memory.
Version 7, revised: the deck was done by lunch; one more
chart hunt later, a colleague carried last quarter's numbers in.
"""

LINE = "The deck was done by lunch. I spent the afternoon hunting one better chart, so Priya walked in with last quarter's numbers."


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
