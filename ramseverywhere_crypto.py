#!/usr/bin/env python3
# --------------------------------------------
# ramseverywhere_crypto.py
# Interactive launcher for the ramseverywhere crypto lab.
#
# Run:
#   python3 ramseverywhere_crypto.py
#   python -m ramseverywhere_crypto   (after pip install -e .)
# --------------------------------------------

from __future__ import annotations

import os
import subprocess
import sys

def _resolve_tools_dir() -> str:
    """Find tools/ whether running from repo or after pip install."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "tools"),
        os.path.join(os.getcwd(), "tools"),
    ]
    try:
        import tools as tools_pkg  # type: ignore

        candidates.insert(0, os.path.dirname(tools_pkg.__file__ or here))
    except Exception:
        pass
    for path in candidates:
        if path and os.path.isdir(path) and os.path.isfile(os.path.join(path, "_brand.py")):
            return path
    return os.path.join(here, "tools")


ROOT = os.path.dirname(os.path.abspath(__file__))
TOOLS_DIR = _resolve_tools_dir()
sys.path.insert(0, TOOLS_DIR)

from _brand import LAB_NAME, TAG, VERSION, banner, err, footer, info, ok  # noqa: E402

# description, script, flag prompts
# Flag format shown to user: "-x (what to type)"
# Empty list = no prompts (rare)
TOOLS: list[tuple[str, str, list[str]]] = [
    ("Encode a string to Base64", "base64_encoder.py", ["-s (string to encode)"]),
    ("Decode a Base64 string", "base64_decoder.py", ["-s (Base64 string)"]),
    ("Convert ASCII to Binary", "ascii_to_binary.py", ["-s (ASCII string)"]),
    ("Convert Binary to ASCII", "binary_to_ascii.py", ["-b (Binary string)"]),
    ("Convert ASCII to Hex", "ascii_to_hex.py", ["-s (ASCII string)"]),
    ("Convert Hex to ASCII", "hex_to_ascii.py", ["-x (Hex string)"]),
    ("Convert Hex to Binary", "hex_to_binary.py", ["-x (Hex string)"]),
    ("Convert Binary to Hex", "binary_to_hex.py", ["-b (Binary string)"]),
    ("Hex → ASCII + Binary", "hex_converter.py", ["-x (Hex string)"]),
    ("XOR encrypt (1-byte key)", "xor_encrypt.py", ["-s (String)", "-k (Key 0-255)"]),
    ("XOR decrypt hex with string key", "xor_with_key.py", ["-x (Hex string)", "-k (Key)"]),
    (
        "Brute-force single-byte XOR",
        "xor_custom_brute.py",
        ["-x (Hex string)", "--filter (text filter, blank = printable only)"],
    ),
    ("Base64 then XOR decrypt", "base64_xor_decoder.py", ["-b (Base64 string)", "-k (Key)"]),
    (
        "AES encrypt (ECB/CBC)",
        "aes_encryptor.py",
        [
            "-m (Mode: ecb/cbc)",
            "-k (Key 16/24/32 bytes)",
            "-p (Plaintext)",
            "-i (IV for CBC only — blank for ECB)",
        ],
    ),
    (
        "AES decrypt (ECB/CBC)",
        "aes_decryptor.py",
        [
            "-m (Mode: ecb/cbc)",
            "-k (Key 16/24/32 bytes)",
            "-c (Base64 ciphertext)",
            "-i (IV for CBC only — blank for ECB)",
        ],
    ),
    ("URL-decode string", "url_decoder.py", ["-u (URL encoded string)"]),
    (
        "ROT13 / Caesar cipher",
        "rot13_caesar.py",
        ["-s (Text)", "-k (Shift, default 13)", "-d (decrypt? y/N)"],
    ),
    ("Hash generator (md5/sha)", "hash_gen.py", ["-s (Text)", "-a (md5/sha1/sha256/sha512/all)"]),
    ("Magic multi-layer decode", "magic_decode.py", ["-s (Encoded blob)"]),
    ("JWT header/payload decoder", "jwt_decoder.py", ["-s (JWT token)"]),
]


def _prompt_flags(flag_specs: list[str]) -> list[str]:
    args: list[str] = []
    if not flag_specs:
        return args

    info("Required inputs:")
    for flag in flag_specs:
        print(f"  -> {flag}")
    print("-" * 28)

    for flag in flag_specs:
        tokens = flag.split()
        short_flag = tokens[0]
        desc = " ".join(tokens[1:]).strip("()")
        user_input = input(f"{short_flag} ({desc}): ").strip()

        # Special cases
        if short_flag == "-i" and user_input == "":
            continue
        if short_flag == "--filter" and user_input == "":
            args.append("--printable")
            continue
        if short_flag == "-d":
            # y/N decrypt toggle for rot13
            if user_input.lower() in ("y", "yes", "1", "true"):
                args.append("-d")
            continue
        if short_flag == "-k" and "Shift" in desc and user_input == "":
            # default shift 13 handled by tool
            continue
        if short_flag == "-a" and user_input == "":
            args.extend(["-a", "all"])
            continue

        if user_input == "" and short_flag in ("-k",):
            # missing required key etc. — still pass empty and let tool error
            pass

        args.extend([short_flag, user_input])
    return args


def launch(index: int) -> None:
    desc, script, flag_specs = TOOLS[index]
    script_path = os.path.join(TOOLS_DIR, script)
    if not os.path.isfile(script_path):
        err(f"Tool not found: {script_path}")
        return

    ok(f"Launching: {desc}")
    cli_args = _prompt_flags(flag_specs)
    info(f"Running: {script} {' '.join(cli_args)}")
    print()
    subprocess.run([sys.executable, script_path, *cli_args], check=False)
    input("\n[Press Enter to return to menu]")


def main() -> None:
    while True:
        banner(LAB_NAME, f"tag: {TAG} · v{VERSION}")
        print()
        for i, (desc, _, _) in enumerate(TOOLS, start=1):
            print(f"  {i:2d}. {desc}")
        print("   0. Exit")
        print("-" * 42)

        choice = input(f"[{TAG}] select tool: ").strip()
        if choice == "0":
            ok("Stay sharp. Happy hacking.")
            footer()
            break
        if choice.isdigit() and 1 <= int(choice) <= len(TOOLS):
            launch(int(choice) - 1)
        else:
            err("Invalid selection. Try again.")


if __name__ == "__main__":
    main()
