#!/usr/bin/env python3
"""Shared argparse helpers for ramseverywhere crypto tools."""

from __future__ import annotations

import argparse
from pathlib import Path

from _brand import err


def add_text_input(
    parser: argparse.ArgumentParser,
    *,
    short: str = "-s",
    long: str = "--string",
    help_text: str = "Input text/string",
    dest: str = "string",
) -> None:
    """Add mutually exclusive -s/--string and -f/--file inputs."""
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(short, long, dest=dest, help=help_text)
    group.add_argument(
        "-f",
        "--file",
        dest="file",
        help="Read input from a file (utf-8 text)",
    )


def add_optional_text_input(
    parser: argparse.ArgumentParser,
    *,
    short: str = "-s",
    long: str = "--string",
    help_text: str = "Input text/string",
    dest: str = "string",
) -> None:
    """Same as add_text_input but neither is required (caller validates)."""
    parser.add_argument(short, long, dest=dest, help=help_text)
    parser.add_argument(
        "-f",
        "--file",
        dest="file",
        help="Read input from a file (utf-8 text)",
    )


def resolve_text(args: argparse.Namespace, attr: str = "string") -> str:
    """Return string from -s or contents of -f."""
    file_path = getattr(args, "file", None)
    if file_path:
        path = Path(file_path)
        if not path.is_file():
            err(f"File not found: {file_path}")
            raise SystemExit(1)
        # utf-8-sig strips BOM; also tolerate UTF-16 from Windows editors/echo
        raw = path.read_bytes()
        for enc in ("utf-8-sig", "utf-16", "utf-16-le", "latin-1"):
            try:
                text = raw.decode(enc)
                if "\x00" in text and enc.startswith("utf-8"):
                    continue
                return text.strip().replace("\x00", "")
            except Exception:
                continue
        return raw.decode("utf-8", errors="replace").strip()

    value = getattr(args, attr, None)
    if value is None or value == "":
        err("Provide input with the string flag or -f/--file")
        raise SystemExit(1)
    return value
