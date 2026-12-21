#!/usr/bin/env python3
"""Write Santa's one-line late-delivery excuse to /output/entry.txt.

Intent: a named neighbour, a signed-for parcel, and Santa catching her
wrapping his own present — the excuse and the twist in one breath.
"""
import os

LINE = (
    "Sorry I'm late. Mrs. Patel signed for this in December; "
    "I caught her wrapping it as my present."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
