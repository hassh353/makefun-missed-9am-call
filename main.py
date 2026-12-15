#!/usr/bin/env python3
"""Entry for make.fun: Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one excuse line to /output/entry.txt (the gate path), falling
back to ./output/entry.txt when /output is not writable locally.
Gate: UTF-8 text, 1 to 120 characters, not only white space.

The excuse turns on a familiar video-call mix-up: joining yesterday's
meeting link and waiting there, certain the others were late, while
today's real 9 AM call went ahead without the narrator. Keeping the
whole reversal inside one self-contained sentence lets the final
blame land as the punchline, with no extra setup needed.
"""

import os

ENTRY = (
    "Sorry, I spent the 9 AM call in yesterday's waiting room, "
    "confidently blaming everyone else for being late."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, gate allows 1-120"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
