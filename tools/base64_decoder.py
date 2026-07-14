#!/usr/bin/env python3
# --------------------------------------------
# base64_decoder.py  |  ramseverywhere
# Decode Base64 → text or hex bytes.
#
# Usage:
#   python3 base64_decoder.py -s SGVsbG8=
#   python3 base64_decoder.py -f cipher.b64
# --------------------------------------------

import argparse
import base64

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("base64_decoder", "Base64 → text/bytes")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Decode a Base64 string")
    add_text_input(parser, help_text="Base64-encoded string")
    args = parser.parse_args()

    data = resolve_text(args)
    try:
        raw = base64.b64decode(data)
        try:
            ok(f"Decoded (text): {raw.decode()}")
        except UnicodeDecodeError:
            ok(f"Decoded (hex): {raw.hex()}")
            ok(f"Raw bytes: {raw!r}")
    except Exception as e:
        err(f"Error decoding Base64: {e}")
        raise SystemExit(1)
    footer()


if __name__ == "__main__":
    main()
