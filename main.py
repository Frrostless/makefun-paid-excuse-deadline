#!/usr/bin/env python3
"""Excuse Me, I Missed the Deadline entry: one excuse line.

The brief rewards a one-line excuse for missing a work deadline that
reads instantly as such, turns in its last few words, could be said
out loud in an office, wastes no words, and sticks in the memory.
Version 2, revised: the link went out on time, the permission never
did, and everyone was locked out punctually.
"""

LINE = (
    "I sent the link, but not the permission, "
    "so everyone was locked out on time."
)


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
