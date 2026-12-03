#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The One Percent Excuse — make.fun bounty entry.

Writes exactly one line — the excuse a laptop gives as it dies at
one percent battery — to /output/entry.txt.

The joke's angle: the laptop was never really about to die at one
percent — it was testing how long its user would keep believing in it.
"""

from pathlib import Path

ENTRY = "I've been at one percent for twenty minutes. I just wanted to see how long you'd keep believing in me."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
