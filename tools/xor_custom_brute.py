#!/usr/bin/env python3
# --------------------------------------------
# xor_custom_brute.py  |  ramseverywhere
# Brute-force single-byte XOR (keys 0-255).
#
# NOTE: filter flag is --filter (not -f).
#       -f / --file is reserved for reading hex from a file.
# --------------------------------------------

import argparse
import binascii

from _brand import banner, err, footer, info, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("xor_custom_brute", "brute single-byte XOR 0-255")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Brute-force single-byte XOR")
    add_text_input(
        parser,
        short="-x",
        long="--hex",
        dest="string",
        help_text="Hex-encoded XOR data",
    )
    parser.add_argument(
        "--filter",
        dest="filter_text",
        default="",
        help='Only print results containing this text (e.g. flag{)',
    )
    parser.add_argument(
        "--printable",
        action="store_true",
        help="Only print fully printable ASCII results (default if no --filter)",
    )
    args = parser.parse_args()

    cleaned = resolve_text(args).replace(" ", "").replace("0x", "")
    try:
        data = binascii.unhexlify(cleaned)
    except Exception as e:
        err(f"Invalid hex: {e}")
        raise SystemExit(1)

    hits = 0
    for key in range(256):
        decrypted = "".join(chr(b ^ key) for b in data)
        printable = all(32 <= ord(c) < 127 for c in decrypted)

        if args.filter_text:
            if args.filter_text not in decrypted:
                continue
        elif args.printable or not args.filter_text:
            # default behaviour: show printable candidates
            if not printable:
                continue

        ok(f"Key {key:3d} (0x{key:02x}) -> {decrypted}")
        hits += 1

    if hits == 0:
        info("No matching results. Try a different --filter.")
    else:
        info(f"Hits: {hits}")
    footer()


if __name__ == "__main__":
    main()
