#!/usr/bin/env python3
# --------------------------------------------
# base64_encoder.py  |  ramseverywhere
# Encode plain text into Base64.
#
# Usage:
#   python3 base64_encoder.py -s "flag{123}"
#   python3 base64_encoder.py -f payload.txt
# --------------------------------------------

import argparse
import base64

from _brand import banner, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("base64_encoder", "text → Base64")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Encode a string to Base64")
    add_text_input(parser, help_text="Plain text to encode")
    args = parser.parse_args()

    data = resolve_text(args)
    encoded = base64.b64encode(data.encode()).decode()
    ok(f"Base64: {encoded}")
    footer()


if __name__ == "__main__":
    main()
