#!/usr/bin/env python3
# --------------------------------------------
# ascii_to_binary.py  |  ramseverywhere
# Each ASCII char → 8-bit binary.
# Example: Man → 01001101 01100001 01101110
# --------------------------------------------

import argparse

from _brand import banner, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("ascii_to_binary", "ASCII → 8-bit binary")
    parser = argparse.ArgumentParser(description="[ramseverywhere] ASCII to binary")
    add_text_input(parser, help_text="ASCII string")
    args = parser.parse_args()

    data = resolve_text(args)
    binary = " ".join(format(ord(c), "08b") for c in data)
    ok(f"Binary: {binary}")
    footer()


if __name__ == "__main__":
    main()
