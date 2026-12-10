#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single original one-line joke about the moment a phone
dies at 1% battery to /output/entry.txt. No external dependencies.
"""

import os

JOKE = "My phone died at 1% halfway through my dramatic goodbye text \u2014 my last words to the world were 'goodb'."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    # Self-check against the competition gate: 1-140 characters, one line.
    if not 1 <= len(text) <= 140 or "\n" in text:
        raise ValueError("joke does not satisfy the 1-140 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
