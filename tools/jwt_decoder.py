#!/usr/bin/env python3
# --------------------------------------------
# jwt_decoder.py  |  ramseverywhere
# Decode JWT header + payload (no signature verify).
# Perfect for CTF / recon — NOT for trusting tokens.
#
# Usage:
#   python3 jwt_decoder.py -s "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyIjoiYWRtaW4ifQ.sig"
#   python3 jwt_decoder.py -f token.txt
# --------------------------------------------

from __future__ import annotations

import argparse
import base64
import json

from _brand import banner, err, footer, info, ok, raw
from _common import add_text_input, resolve_text


def b64url_decode(segment: str) -> bytes:
    pad = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + pad)


def pretty(data: bytes) -> str:
    try:
        obj = json.loads(data.decode())
        return json.dumps(obj, indent=2)
    except Exception:
        return data.decode(errors="replace")


def main() -> None:
    banner("jwt_decoder", "JWT header/payload viewer (no verify)")
    parser = argparse.ArgumentParser(description="[ramseverywhere] JWT decoder")
    add_text_input(parser, help_text="JWT string (header.payload.signature)")
    args = parser.parse_args()

    token = resolve_text(args).strip().strip('"').strip("'")
    parts = token.split(".")
    if len(parts) < 2:
        err("Not a JWT — expected at least header.payload[.signature]")
        raise SystemExit(1)

    labels = ["header", "payload", "signature"]
    info(f"Segments: {len(parts)}")

    for i, part in enumerate(parts[:3]):
        label = labels[i] if i < len(labels) else f"part{i}"
        if label == "signature":
            ok(f"signature (raw base64url): {part}")
            continue
        try:
            decoded = b64url_decode(part)
            ok(f"{label}:")
            for line in pretty(decoded).splitlines():
                raw(f"  {line}")
        except Exception as e:
            err(f"Failed to decode {label}: {e}")

    if len(parts) == 3:
        info("Signature is NOT verified by this tool (decode-only).")
    footer()


if __name__ == "__main__":
    main()
