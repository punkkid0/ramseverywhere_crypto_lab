#!/usr/bin/env python3
# --------------------------------------------
# xor_with_key.py  |  ramseverywhere
# Repeating-key XOR decrypt on hex ciphertext.
# --------------------------------------------

import argparse

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def xor_decrypt(hex_string: str, key: str) -> bytes:
    data = bytes.fromhex(hex_string.replace(" ", "").replace("0x", ""))
    key_bytes = key.encode()
    return bytes(b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(data))


def main() -> None:
    banner("xor_with_key", "repeating-key XOR on hex")
    parser = argparse.ArgumentParser(description="[ramseverywhere] XOR decrypt hex with string key")
    add_text_input(
        parser,
        short="-x",
        long="--hex",
        dest="string",
        help_text="Hex-encoded ciphertext",
    )
    parser.add_argument("-k", "--key", required=True, help="XOR key (string)")
    args = parser.parse_args()

    try:
        result = xor_decrypt(resolve_text(args), args.key)
        ok(f"Decrypted (text): {result.decode(errors='ignore')}")
        ok(f"Decrypted (hex) : {result.hex()}")
    except Exception as e:
        err(f"Error: {e}")
        raise SystemExit(1)
    footer()


if __name__ == "__main__":
    main()
