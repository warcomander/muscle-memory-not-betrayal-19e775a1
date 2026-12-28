#!/usr/bin/env python3
"""Muscle Memory, Not Betrayal - one-sentence umbrella excuse entry."""
import os

ENTRY = (
    "I kept you dry through forty drizzles since March, and after you "
    "opened me upside down for keys, change and one meatball, flipping "
    "in the downpour was muscle memory, not betrayal."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
