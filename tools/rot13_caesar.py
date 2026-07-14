#!/usr/bin/env python3
# --------------------------------------------
# rot13_caesar.py  |  ramseverywhere
# ROT13 / Caesar cipher (shift letters A-Z / a-z).
#
# Usage:
#   python3 rot13_caesar.py -s "uryyb"           # default shift 13 (ROT13)
#   python3 rot13_caesar.py -s "Khoor" -k 3 -d # decrypt Caesar shift 3
#   python3 rot13_caesar.py -s "Hello" -k 3    # encrypt Caesar shift 3
#   python3 rot13_caesar.py -s "Khoor" --brute # try all shifts 0-25
# --------------------------------------------

import argparse
import string

from _brand import banner, footer, info, ok
from _common import add_text_input, resolve_text


def shift_text(text: str, key: int) -> str:
    key %= 26
    out = []
    for ch in text:
        if ch in string.ascii_lowercase:
            base = ord("a")
            out.append(chr(base + (ord(ch) - base + key) % 26))
        elif ch in string.ascii_uppercase:
            base = ord("A")
            out.append(chr(base + (ord(ch) - base + key) % 26))
        else:
            out.append(ch)
    return "".join(out)


def main() -> None:
    banner("rot13_caesar", "ROT13 / Caesar cipher")
    parser = argparse.ArgumentParser(description="[ramseverywhere] ROT13 / Caesar tool")
    add_text_input(parser, help_text="Text to transform")
    parser.add_argument(
        "-k",
        "--key",
        type=int,
        default=13,
        help="Shift amount (default: 13 = ROT13)",
    )
    parser.add_argument(
        "-d",
        "--decrypt",
        action="store_true",
        help="Decrypt (apply negative shift)",
    )
    parser.add_argument(
        "--brute",
        action="store_true",
        help="Try all shifts 0-25 (ignore -k/-d)",
    )
    args = parser.parse_args()
    data = resolve_text(args)

    if args.brute:
        info("Brute-forcing Caesar shifts 0-25")
        for k in range(26):
            ok(f"shift {k:2d}: {shift_text(data, -k)}")
    else:
        key = -args.key if args.decrypt else args.key
        mode = "decrypt" if args.decrypt else "encrypt"
        ok(f"Mode : {mode} | shift={args.key}")
        ok(f"Result: {shift_text(data, key)}")
    footer()


if __name__ == "__main__":
    main()
