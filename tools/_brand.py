#!/usr/bin/env python3
"""
ramseverywhere brand kit — shared by every tool in this lab.

Tag: ramseverywhere
Use: banner at start + [ramseverywhere] prefix on status lines.
"""

from __future__ import annotations

import sys

TAG = "ramseverywhere"
LAB_NAME = "ramseverywhere crypto lab"
VERSION = "1.1.0"

# Optional color (auto-disables if not a TTY)
_USE_COLOR = hasattr(sys.stdout, "isatty") and sys.stdout.isatty()

_C = {
    "reset": "\033[0m",
    "cyan": "\033[36m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "red": "\033[31m",
    "dim": "\033[2m",
    "bold": "\033[1m",
}


def _c(name: str, text: str) -> str:
    if not _USE_COLOR:
        return text
    return f"{_C.get(name, '')}{text}{_C['reset']}"


def banner(tool_name: str, blurb: str = "") -> None:
    """Print the ramseverywhere tool header."""
    line = "─" * 42
    print(_c("cyan", line))
    print(_c("bold", f"  {TAG}") + _c("dim", f"  v{VERSION}"))
    print(_c("cyan", f"  {tool_name}"))
    if blurb:
        print(_c("dim", f"  {blurb}"))
    print(_c("cyan", line))


def prefix() -> str:
    return _c("cyan", f"[{TAG}]")


def ok(msg: str) -> None:
    print(f"{prefix()} {_c('green', '[+]')} {msg}")


def info(msg: str) -> None:
    print(f"{prefix()} {_c('yellow', '[*]')} {msg}")


def err(msg: str) -> None:
    print(f"{prefix()} {_c('red', '[-]')} {msg}", file=sys.stderr)


def raw(msg: str) -> None:
    """Branded line without status glyph."""
    print(f"{prefix()} {msg}")


def footer() -> None:
    print(_c("dim", f"[{TAG}] stay sharp · {LAB_NAME}"))
