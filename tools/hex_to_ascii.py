#!/usr/bin/env python3
# --------------------------------------------
# hex_to_ascii.py  |  ramseverywhere
# Hex string → ASCII text.
# --------------------------------------------

import argparse
import binascii

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("hex_to_ascii", "hex → ASCII")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Hex to ASCII")
    add_text_input(
        parser,
        short="-x",
        long="--hex",
        dest="string",
        help_text="Hex string (even length)",
    )
    args = parser.parse_args()

    cleaned = resolve_text(args).replace(" ", "").replace("0x", "")
    try:
        ok(f"ASCII: {binascii.unhexlify(cleaned).decode()}")
    except Exception as e:
        err(f"Error converting hex to ASCII: {e}")
        raise SystemExit(1)
    footer()


if __name__ == "__main__":
    main()
