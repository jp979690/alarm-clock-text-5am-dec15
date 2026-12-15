#!/usr/bin/env python3
"""The text an alarm clock sends its owner at 5 A.M.

Not a snooze joke: the clock is a fellow sufferer, awake all
night, doing its one job, and quietly resentful that it gets
blamed for the hour its owner chose. Ends with a period, as
the brief asks, and stays inside the 140-character gate.
"""

import os

LIMIT = 140  # the competition gate, in characters
LINE = (
    "It's 5 a.m. You picked this hour, I just work here, so "
    "up you get and stop glaring at the messenger."
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
