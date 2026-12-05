#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line roasting my own Wi-Fi network to
/output/entry.txt (the gate requires 1-180 characters, one line).

The roast: full bars that lie, calls dropped mid-sentence, and a
router that only works in the one corner of the flat — a network
with no spine and a fear of commitment.
"""

import os

ENTRY = (
    "My Wi-Fi has full bars and no spine \u2014 it drops every call "
    "mid-sentence, then only works in the one corner of the flat "
    "where the router hides from commitment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
