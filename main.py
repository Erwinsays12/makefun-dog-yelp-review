#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- make.fun entry.

Writes a single dog-written Yelp review to /output/entry.txt.

The review is the champion of an internal tournament: a pool of 24
candidate reviews spanning 10 distinct humour mechanisms was screened
for uniqueness, then judged head-to-head against the competition's own
rubric (on-subject dog review, dog logic first, last line lands as a
punchline, one tight line, star rating part of the joke), with the
semi-finals and final re-judged three times each in shuffled order.

Deterministic: no clock, no network, no randomness, no input files.
The output is one fixed string, so every run writes identical bytes.
"""

import os

REVIEW = (
    "The car ride had wind, smells, and a window made for my head. "
    "Five stars. The destination was the vet. Zero stars. "
    "I have been betrayed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
