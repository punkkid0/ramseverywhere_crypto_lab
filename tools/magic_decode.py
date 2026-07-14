#!/usr/bin/env python3
# --------------------------------------------
# magic_decode.py  |  ramseverywhere
# CyberChef-lite: peel common CTF layers automatically.
# Tries URL-decode, Base64, Hex (and repeats) until stable.
#
# Usage:
#   python3 magic_decode.py -s "aGVsbG8="
#   python3 magic_decode.py -s "%66%6C%61%67"
#   python3 magic_decode.py -f layered.txt --max 8
# --------------------------------------------

from __future__ import annotations

import argparse
import base64
import binascii
import re
import string
import urllib.parse

from _brand import banner, footer, info, ok, raw
from _common import add_text_input, resolve_text

PRINTABLE = set(string.printable)


def mostly_printable(text: str, threshold: float = 0.85) -> bool:
    if not text:
        return False
    good = sum(1 for c in text if c in PRINTABLE)
    return (good / len(text)) >= threshold


def try_url(data: str) -> str | None:
    if "%" not in data and "+" not in data:
        return None
    decoded = urllib.parse.unquote_plus(data)
    return decoded if decoded != data else None


def looks_like_b64(data: str) -> bool:
    cleaned = re.sub(r"\s+", "", data)
    if len(cleaned) < 8:
        return False
    if not re.fullmatch(r"[A-Za-z0-9+/_-]+={0,2}", cleaned):
        return False
    # Prefer strings that *look* encoded (mixed case / +/ or length multiple of 4)
    if " " in data.strip():
        return False
    return True


def try_base64(data: str) -> str | None:
    if not looks_like_b64(data):
        return None
    cleaned = re.sub(r"\s+", "", data)
    pad = (-len(cleaned)) % 4
    trial = cleaned + ("=" * pad)
    trial_std = trial.replace("-", "+").replace("_", "/")
    for candidate in (trial, trial_std):
        try:
            raw_bytes = base64.b64decode(candidate, validate=False)
        except Exception:
            continue
        if not raw_bytes:
            continue
        # Reject tiny expansion nonsense / empty
        if len(raw_bytes) < 1:
            continue
        try:
            text = raw_bytes.decode()
        except UnicodeDecodeError:
            # Only accept binary if original really looked like pure b64 and output is short-ish
            return None
        if mostly_printable(text) and text != data:
            # Avoid "decoding" normal words that accidentally charset-match
            if text.isalpha() and cleaned.isalpha() and len(cleaned) < 12:
                # still allow real short tokens like ZmxhZw== (has =) 
                if "=" not in cleaned and not re.search(r"[+/]", cleaned):
                    continue
            return text
    return None


def try_hex(data: str) -> str | None:
    cleaned = re.sub(r"[\s:]", "", data)
    if cleaned.lower().startswith("0x"):
        cleaned = cleaned[2:]
    if len(cleaned) < 2 or len(cleaned) % 2 != 0:
        return None
    if not re.fullmatch(r"[0-9a-fA-F]+", cleaned):
        return None
    # avoid treating short pure-decimal as hex blindly if very short? allow it.
    try:
        raw_bytes = binascii.unhexlify(cleaned)
        text = raw_bytes.decode()
        if mostly_printable(text):
            return text
    except Exception:
        return None
    return None


def looks_like_plaintext(text: str) -> bool:
    """Stop peeling once we clearly have readable text with spaces/words."""
    if not text or not mostly_printable(text, 0.95):
        return False
    if " " in text.strip() and re.search(r"[A-Za-z]{3,}", text):
        return True
    if re.fullmatch(r"[A-Za-z0-9_\-{} .!?]{3,80}", text) and not looks_like_b64(text):
        # short flags / words without b64 shape
        if not re.fullmatch(r"[0-9a-fA-F]+", text):
            return True
    return False


def peel(data: str, max_rounds: int) -> list[tuple[str, str]]:
    steps: list[tuple[str, str]] = []
    current = data.strip()
    for _ in range(max_rounds):
        if looks_like_plaintext(current) and steps:
            break
        changed = False
        for name, fn in (("url", try_url), ("base64", try_base64), ("hex", try_hex)):
            result = fn(current)
            if result is None:
                continue
            if result.startswith("HEX:"):
                steps.append((name, f"(binary) {result[4:]}"))
                current = result[4:]
            else:
                steps.append((name, result))
                current = result
            changed = True
            break
        if not changed:
            break
    return steps


def main() -> None:
    banner("magic_decode", "auto-peel URL / Base64 / Hex layers")
    parser = argparse.ArgumentParser(description="[ramseverywhere] Multi-layer magic decoder")
    add_text_input(parser, help_text="Encoded blob to analyze")
    parser.add_argument("--max", type=int, default=6, help="Max decode rounds (default 6)")
    args = parser.parse_args()

    original = resolve_text(args)
    info(f"Input ({len(original)} chars): {original[:120]}{'...' if len(original) > 120 else ''}")

    steps = peel(original, args.max)
    if not steps:
        ok("No automatic decode found (try XOR/AES tools next)")
    else:
        for i, (name, value) in enumerate(steps, 1):
            raw(f"Layer {i} [{name}]: {value}")
        ok(f"Final: {steps[-1][1]}")
    footer()


if __name__ == "__main__":
    main()
