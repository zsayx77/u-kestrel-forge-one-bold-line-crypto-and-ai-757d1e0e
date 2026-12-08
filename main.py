#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction (one line, at most 200 characters)
to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "In 2027, an AI agent will pay the highest gas fee ever recorded "
    "onchain to win a block \u2014 outbidding every human trader, "
    "with no human in the loop."
)


def main():
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry length %d out of range" % len(text)
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
