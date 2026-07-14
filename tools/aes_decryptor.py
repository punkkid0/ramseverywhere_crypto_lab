#!/usr/bin/env python3
# --------------------------------------------
# aes_decryptor.py  |  ramseverywhere
# AES decrypt (ECB or CBC). Input Base64 ciphertext.
# --------------------------------------------

import argparse
import base64
import sys

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("aes_decryptor", "AES-ECB / AES-CBC decrypt")
    parser = argparse.ArgumentParser(description="[ramseverywhere] AES Decryptor (ECB/CBC)")
    parser.add_argument("-m", "--mode", choices=["ecb", "cbc"], required=True, help="AES mode")
    add_text_input(
        parser,
        short="-c",
        long="--ciphertext",
        dest="string",
        help_text="Base64 ciphertext",
    )
    parser.add_argument("-k", "--key", required=True, help="AES key (16/24/32 chars)")
    parser.add_argument("-i", "--iv", default=None, help="IV (CBC only, 16 chars)")
    args = parser.parse_args()

    key = args.key.encode()
    if len(key) not in (16, 24, 32):
        err(f"Key must be 16, 24, or 32 bytes (got {len(key)})")
        sys.exit(1)

    try:
        ciphertext = base64.b64decode(resolve_text(args))
    except Exception as e:
        err(f"Invalid Base64 ciphertext: {e}")
        sys.exit(1)

    try:
        if args.mode == "ecb":
            cipher = AES.new(key, AES.MODE_ECB)
            decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)
        else:
            if not args.iv:
                err("IV is required for CBC mode (-i)")
                sys.exit(1)
            iv = args.iv.encode()
            if len(iv) != 16:
                err(f"IV must be exactly 16 bytes (got {len(iv)})")
                sys.exit(1)
            cipher = AES.new(key, AES.MODE_CBC, iv)
            decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)

        ok(f"Decrypted: {decrypted.decode(errors='ignore')}")
    except Exception as e:
        err(f"Decrypt failed (wrong key/mode/IV/padding?): {e}")
        sys.exit(1)
    footer()


if __name__ == "__main__":
    main()
