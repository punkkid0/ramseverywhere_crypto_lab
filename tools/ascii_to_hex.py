#!/usr/bin/env python3
# --------------------------------------------
# ascii_to_hex.py  |  ramseverywhere
# ASCII text → hexadecimal.
# --------------------------------------------

import argparse
import binascii

from _brand import banner, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("ascii_to_hex", "ASCII → hex")
    parser = argparse.ArgumentParser(description="[ramseverywhere] ASCII to hex")
    add_text_input(parser, help_text="ASCII string")
    args = parser.parse_args()

    data = resolve_text(args)
    ok(f"Hex: {binascii.hexlify(data.encode()).decode()}")
    footer()


if __name__ == "__main__":
    main()
