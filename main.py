#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry.

Writes one short line, at most 140 characters: the funniest excuse for
missing a deadline, in a single sentence, to /output/entry.txt.

Python 3.13 standard library only. Deterministic, no network, no model
calls. The excuse is a fixed string: a laptop update, dead Wi-Fi and a
cat on the keyboard, in that order.
"""

import os

LINE = (
    "I missed the deadline because my laptop updated, the Wi-Fi died, "
    "and my cat sat on the keyboard \u2014 in that order."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-140 UTF-8 characters, not only
    # whitespace. The line below is 112 characters, safely inside it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
