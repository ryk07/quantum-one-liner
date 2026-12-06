#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes one original quantum-themed comedy line to /output/entry.txt.
Stdlib only. Paths resolved from __file__, never from the working directory.
"""

import os

LINE = (
    "Schrödinger's cat finally came home from the vet — the bill lists it "
    "as both cured and deceased, the vet charged me twice, and the cat is "
    "asleep on my couch right now, judging me in two states at once. "
    "I tried to pet it and got bitten by a cat that may not even exist."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
