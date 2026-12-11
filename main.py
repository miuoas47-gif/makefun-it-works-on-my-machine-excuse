#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Run with no arguments: prints exactly one funny excuse line.
Deterministic: the same line, every run, exit code 0.
"""

EXCUSE = (
    "It works on my machine — which, for the record, is running a Python "
    "I compiled myself in 2019 and have been too scared to touch ever since."
)


def main():
    # One line, no arguments, no randomness, no excuses about the excuse.
    print(EXCUSE)


if __name__ == "__main__":
    main()
