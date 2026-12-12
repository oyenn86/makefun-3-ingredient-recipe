#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive -- make.fun entry.

Writes exactly one line to /output/entry.txt: a 3-ingredient home recipe
that tastes expensive. The line names the three ingredients (eggs, butter,
parmesan) and the one small trick that lifts it -- folding the whisked eggs
through hot butter off the heat, so they turn into a silk sauce instead of
scrambling.

Gate: /output/entry.txt must be UTF-8 text of 1-160 characters, one line,
no trailing newline.
"""

import os

LINE = (
    "Eggs, butter, parmesan: whisk eggs with parmesan, "
    "fold through hot butter off the heat \u2014 "
    "silk sauce that tastes like a Roman trattoria."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
