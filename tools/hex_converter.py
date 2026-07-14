#!/usr/bin/env python3
# --------------------------------------------
# hex_converter.py  |  ramseverywhere
# Hex → ASCII + binary (dual view).
# --------------------------------------------

import argparse

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("hex_converter", "hex → ASCII + binary")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Hex dual converter")
    add_text_input(
        parser,
        short="-x",
        long="--hex",
        dest="string",
        help_text="Hex string to convert",
    )
    args = parser.parse_args()

    cleaned = resolve_text(args).replace(" ", "").replace("0x", "")
    try:
        raw = bytes.fromhex(cleaned)
        try:
            ascii_output = raw.decode()
        except UnicodeDecodeError:
            ascii_output = repr(raw)
        spaced = " ".join(format(b, "08b") for b in raw)
        ok(f"ASCII : {ascii_output}")
        ok(f"Binary: {spaced}")
        ok(f"Bytes : {raw.hex()}")
    except Exception as e:
        err(f"Error: {e}")
        raise SystemExit(1)
    footer()


if __name__ == "__main__":
    main()
