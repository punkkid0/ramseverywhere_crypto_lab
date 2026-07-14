#!/usr/bin/env python3
# --------------------------------------------
# hash_gen.py  |  ramseverywhere
# Generate MD5 / SHA1 / SHA256 hashes.
#
# Usage:
#   python3 hash_gen.py -s "password"
#   python3 hash_gen.py -s "password" -a md5
#   python3 hash_gen.py -f note.txt -a all
# --------------------------------------------

import argparse
import hashlib

from _brand import banner, err, footer, ok
from _common import add_text_input, resolve_text

ALGOS = {
    "md5": hashlib.md5,
    "sha1": hashlib.sha1,
    "sha256": hashlib.sha256,
    "sha512": hashlib.sha512,
}


def main() -> None:
    banner("hash_gen", "MD5 / SHA family digests")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Hash generator")
    add_text_input(parser, help_text="Text to hash")
    parser.add_argument(
        "-a",
        "--algo",
        default="all",
        choices=["md5", "sha1", "sha256", "sha512", "all"],
        help="Hash algorithm (default: all)",
    )
    args = parser.parse_args()

    data = resolve_text(args).encode()
    selected = list(ALGOS.keys()) if args.algo == "all" else [args.algo]

    for name in selected:
        factory = ALGOS.get(name)
        if not factory:
            err(f"Unknown algo: {name}")
            continue
        digest = factory(data).hexdigest()
        ok(f"{name:7s}: {digest}")
    footer()


if __name__ == "__main__":
    main()
