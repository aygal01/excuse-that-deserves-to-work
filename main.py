#!/usr/bin/env python3
"""Print one excuse for being late, in a single line.

The joke turns on a small paradox: getting ready early creates
spare time, and spare time is exactly what gets spent. No traffic,
no alarm clock, and no cat were harmed -- or blamed -- in this line.
"""

EXCUSE = (
    "Sorry I'm late — I got ready so early I had spare time, "
    "and I spent every last minute of it becoming late."
)


def main() -> None:
    """Print the excuse as exactly one line."""
    print(EXCUSE)


if __name__ == "__main__":
    main()
