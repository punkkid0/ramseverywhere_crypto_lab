#!/usr/bin/env python3
# --------------------------------------------
# binary_to_ascii.py  |  ramseverywhere
# Space-separated 8-bit groups → ASCII.
# --------------------------------------------

import argparse

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("binary_to_ascii", "binary → ASCII")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Binary to ASCII")
    add_text_input(
        parser,
        short="-b",
        long="--binary",
        dest="string",
        help_text='Binary groups, e.g. "01001101 01100001"',
    )
    args = parser.parse_args()

    data = resolve_text(args)
    try:
        chunks = data.strip().split()
        ascii_text = "".join(chr(int(bits, 2)) for bits in chunks)
        ok(f"ASCII: {ascii_text}")
    except Exception as e:
        err(f"Error: {e}")
        raise SystemExit(1)
    footer()


if __name__ == "__main__":
    main()
