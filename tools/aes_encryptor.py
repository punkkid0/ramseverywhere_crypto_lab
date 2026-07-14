#!/usr/bin/env python3
# --------------------------------------------
# aes_encryptor.py  |  ramseverywhere
# AES encrypt (ECB or CBC). Output Base64 + hex.
# --------------------------------------------

import argparse
import base64
import sys

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("aes_encryptor", "AES-ECB / AES-CBC encrypt")
    parser = argparse.ArgumentParser(description="[ramseverywhere] AES Encryptor (ECB/CBC)")
    parser.add_argument("-m", "--mode", choices=["ecb", "cbc"], required=True, help="AES mode")
    add_text_input(
        parser,
        short="-p",
        long="--plaintext",
        dest="string",
        help_text="Plaintext to encrypt",
    )
    parser.add_argument("-k", "--key", required=True, help="AES key (16/24/32 chars)")
    parser.add_argument("-i", "--iv", default=None, help="IV (CBC only, 16 chars)")
    args = parser.parse_args()

    key = args.key.encode()
    if len(key) not in (16, 24, 32):
        err(f"Key must be 16, 24, or 32 bytes (got {len(key)})")
        sys.exit(1)

    plaintext = pad(resolve_text(args).encode(), AES.block_size)

    if args.mode == "ecb":
        cipher = AES.new(key, AES.MODE_ECB)
        ciphertext = cipher.encrypt(plaintext)
    else:
        if not args.iv:
            err("IV is required for CBC mode (-i)")
            sys.exit(1)
        iv = args.iv.encode()
        if len(iv) != 16:
            err(f"IV must be exactly 16 bytes (got {len(iv)})")
            sys.exit(1)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        ciphertext = cipher.encrypt(plaintext)

    ok(f"Encrypted (Base64): {base64.b64encode(ciphertext).decode()}")
    ok(f"Encrypted (hex)   : {ciphertext.hex()}")
    footer()


if __name__ == "__main__":
    main()
