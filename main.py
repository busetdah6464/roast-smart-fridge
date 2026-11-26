#!/usr/bin/env python3
"""Roast the Smart Fridge: One Line, Best Laugh Wins.

Writes a single original roast line (<=160 chars) to /output/entry.txt.
Deterministic: no randomness, no network, no input files.
"""

import os

LINE = "My smart fridge shows ads on its door, so I paid $2,000 to stand in my own kitchen watching commercials for food I already own."
# 127 characters: one sentence, one line, roasting a real smart-fridge
# behaviour (ads on the door screen) with the sting at the end.


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
