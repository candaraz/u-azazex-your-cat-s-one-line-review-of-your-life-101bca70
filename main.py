#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices."""

import os

REVIEW = (
    "Three stars: at 2 a.m. he confessed the $4,000 'work course' was a "
    "motorbike his girlfriend thinks is a tax bill; I kept his secret. "
    "He stores the helmet in my box."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
