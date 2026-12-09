#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices."""

import os

REVIEW = (
    "Two stars: he tells his boss, mother and girlfriend 'I'm fine,' "
    "then cries into my fur at 1 a.m.; my silence costs one tuna, "
    "payable before breakfast."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
