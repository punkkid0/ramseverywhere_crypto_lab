#!/usr/bin/env python3
# --------------------------------------------
# binary_to_hex.py  |  ramseverywhere
# Binary groups → hex.
# --------------------------------------------

import argparse

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("binary_to_hex", "binary → hex")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Binary to hex")
    add_text_input(
        parser,
        short="-b",
        long="--binary",
        dest="string",
        help_text='Binary groups, e.g. "0100 1111"',
    )
    args = parser.parse_args()

    data = resolve_text(args)
    try:
        chunks = data.strip().split()
        hex_str = "".join(format(int(bits, 2), "x") for bits in chunks)
        ok(f"Hex: {hex_str}")
    except Exception as e:
        err(f"Error: {e}")
        raise SystemExit(1)
    footer()


if __name__ == "__main__":
    main()
