#!/usr/bin/env python3
# --------------------------------------------
# hex_to_binary.py  |  ramseverywhere
# Each hex digit → 4-bit binary.
# --------------------------------------------

import argparse

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("hex_to_binary", "hex → 4-bit groups")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Hex to binary")
    add_text_input(
        parser,
        short="-x",
        long="--hex",
        dest="string",
        help_text="Hex string",
    )
    args = parser.parse_args()

    cleaned = resolve_text(args).replace(" ", "").replace("0x", "")
    try:
        binary = " ".join(format(int(c, 16), "04b") for c in cleaned)
        ok(f"Binary: {binary}")
    except Exception as e:
        err(f"Error: {e}")
        raise SystemExit(1)
    footer()


if __name__ == "__main__":
    main()
