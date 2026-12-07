#!/usr/bin/env python3
"""make.fun one-liner entry: The GPS Has No Idea Where You Are.

Writes a single GPS-spoken joke line to /output/entry.txt.
Stdlib only, deterministic.
"""
import os

ENTRY = "In 200 metres, turn left into the cornfield. I have checked twice, and the cornfield is definitely a road."

# Self-check gate: the brief bans the worn-out recalculating gag in any form,
# and the entry must be one spoken line (no newline, no banned template words).
BANNED = ("recalculat", "PXIO", "quoter", "swap", "claim", "$0")


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    lowered = text.lower()
    for word in BANNED:
        assert word.lower() not in lowered, "banned word in entry: %s" % word
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
