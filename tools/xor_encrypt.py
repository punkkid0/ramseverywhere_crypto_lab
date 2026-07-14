#!/usr/bin/env python3
# --------------------------------------------
# xor_encrypt.py  |  ramseverywhere
# Single-byte XOR encrypt (key 0-255).
# --------------------------------------------

import argparse

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("xor_encrypt", "single-byte XOR encrypt")
    parser = argparse.ArgumentParser(description="[ramseverywhere] XOR encrypt (1-byte key)")
    add_text_input(parser, help_text="String to encrypt")
    parser.add_argument("-k", "--key", type=int, required=True, help="Key (0-255)")
    args = parser.parse_args()

    if not 0 <= args.key <= 255:
        err("Key must be between 0 and 255")
        raise SystemExit(1)

    data = resolve_text(args)
    xor_bytes = bytes(ord(c) ^ args.key for c in data)
    preview = "".join(chr(b) if 32 <= b < 127 else "." for b in xor_bytes)
    ok(f"XOR bytes : {xor_bytes!r}")
    ok(f"XOR hex   : {xor_bytes.hex()}")
    ok(f"Preview   : {preview}")
    footer()


if __name__ == "__main__":
    main()
