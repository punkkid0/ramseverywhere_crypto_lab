#!/usr/bin/env python3
# --------------------------------------------
# base64_xor_decoder.py  |  ramseverywhere
# Base64 decode, then repeating-key XOR.
# --------------------------------------------

import argparse
import base64

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def base64_xor_decode(b64_str: str, key: str) -> bytes:
    decoded = base64.b64decode(b64_str)
    key_bytes = key.encode()
    return bytes(b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(decoded))


def main() -> None:
    banner("base64_xor_decoder", "Base64 → XOR decrypt")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Base64 + XOR decode")
    add_text_input(
        parser,
        short="-b",
        long="--base64",
        dest="string",
        help_text="Base64-encoded string",
    )
    parser.add_argument("-k", "--key", required=True, help="XOR key (string)")
    args = parser.parse_args()

    try:
        result = base64_xor_decode(resolve_text(args), args.key)
        ok(f"Decrypted (text): {result.decode(errors='ignore')}")
        ok(f"Decrypted (hex) : {result.hex()}")
    except Exception as e:
        err(f"Error: {e}")
        raise SystemExit(1)
    footer()


if __name__ == "__main__":
    main()
