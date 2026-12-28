#!/usr/bin/env python3
"""Muscle Memory, Not Betrayal: the umbrella's one-sentence excuse.

Forty drizzles of loyal service since March, then opened upside down
for keys, change and one meatball - flipping in the downpour was
muscle memory, not betrayal.
"""
import os

EXCUSE = (
    "I kept you dry through forty drizzles since March, and after you "
    "opened me upside down for keys, change and one meatball, flipping "
    "in the downpour was muscle memory, not betrayal."
)


def write_entry():
    """Validate the excuse, then write it where the grader looks."""
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1
    assert "\n" not in EXCUSE and EXCUSE.strip() == EXCUSE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # The grader reads exactly this file: one sentence, no newline.
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    write_entry()
