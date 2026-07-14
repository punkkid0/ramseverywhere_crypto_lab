#!/usr/bin/env python3
# --------------------------------------------
# url_decoder.py  |  ramseverywhere
# Decode URL-encoded text (%66%6C%61%67 → flag).
# --------------------------------------------

import argparse
import urllib.parse

from _brand import banner, footer, ok
from _common import add_text_input, resolve_text


def main() -> None:
    banner("url_decoder", "URL-decode %xx sequences")
    parser = argparse.ArgumentParser(description="[ramseverywhere] URL decoder")
    add_text_input(
        parser,
        short="-u",
        long="--url",
        dest="string",
        help_text="URL-encoded string",
    )
    args = parser.parse_args()

    ok(f"Decoded: {urllib.parse.unquote(resolve_text(args))}")
    footer()


if __name__ == "__main__":
    main()
