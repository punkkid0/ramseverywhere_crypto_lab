# ramseverywhere crypto lab

[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.1.0-informational.svg)](https://github.com/punkkid0/ramseverywhere_crypto_lab)
[![Platform](https://img.shields.io/badge/platform-Kali%20%7C%20Linux%20%7C%20Windows-lightgrey.svg)](https://github.com/punkkid0/ramseverywhere_crypto_lab)

**Interactive CLI crypto toolkit for CTFs, labs, and hands-on learning.**

Built under the **`ramseverywhere`** brand — encoding helpers, XOR attacks, AES (ECB/CBC), hashing, JWT inspection, and multi-layer auto-decode in one portable lab.

> For education, CTF practice, and **authorized** security testing only.

---

## Features

- **20 CLI tools** covering the encodings and crypto primitives you hit first in CTFs
- **Interactive launcher** — pick a tool, enter values, no flag memorization required
- **Direct CLI mode** — every script supports `argparse` and `-h`
- **File input (`-f`)** — feed payloads from disk as well as flags
- **Consistent branding** — banner + `[ramseverywhere]` status lines on every tool
- **Installable package** — `pip install -e .` exposes `ramseverywhere-crypto`
- **Cross-platform** — Kali Linux, other Linux distros, and Windows

---

## Demo

```text
$ python3 ramseverywhere_crypto.py

──────────────────────────────────────────
  ramseverywhere  v1.1.0
  ramseverywhere crypto lab
  tag: ramseverywhere · v1.1.0
──────────────────────────────────────────

   1. Encode a string to Base64
   2. Decode a Base64 string
  ...
  19. Magic multi-layer decode
  20. JWT header/payload decoder
   0. Exit
```

```bash
$ python3 tools/magic_decode.py -s "aGVsbG8gY3J5cHRv"
[ramseverywhere] [+] Final: hello crypto

$ python3 tools/aes_decryptor.py -m ecb -k "ramseverywhere##" -c "1RKWg9k/..."
[ramseverywhere] [+] Decrypted: marvellousisaram
```

---

## Quick start

### Clone

```bash
git clone https://github.com/punkkid0/ramseverywhere_crypto_lab.git
cd ramseverywhere_crypto_lab
```

### Install dependencies

```bash
pip install -r requirements.txt
```

**Kali Linux (system package):**

```bash
sudo apt update
sudo apt install -y python3-pycryptodome
```

### Run the launcher

```bash
python3 ramseverywhere_crypto.py
```

**Windows:**

```powershell
python ramseverywhere_crypto.py
```

### Optional: install as a command

```bash
pip install -e .
ramseverywhere-crypto
```

---

## Tool catalog

### Encoding & conversion

| Tool | Description |
|------|-------------|
| `base64_encoder.py` / `base64_decoder.py` | Base64 encode and decode |
| `ascii_to_binary.py` / `binary_to_ascii.py` | ASCII ↔ 8-bit binary |
| `ascii_to_hex.py` / `hex_to_ascii.py` | ASCII ↔ hex |
| `hex_to_binary.py` / `binary_to_hex.py` | Hex ↔ binary groups |
| `hex_converter.py` | Hex → ASCII + binary in one view |
| `url_decoder.py` | URL percent-decoding |

### XOR

| Tool | Description |
|------|-------------|
| `xor_encrypt.py` | Single-byte XOR encrypt (key `0–255`) |
| `xor_with_key.py` | Repeating string-key XOR on hex data |
| `xor_custom_brute.py` | Brute-force single-byte XOR with filters |
| `base64_xor_decoder.py` | Base64 decode, then XOR |

### Block ciphers & modern helpers

| Tool | Description |
|------|-------------|
| `aes_encryptor.py` / `aes_decryptor.py` | AES-ECB / AES-CBC (Base64 I/O) |
| `rot13_caesar.py` | ROT13 / Caesar cipher (+ shift brute) |
| `hash_gen.py` | MD5, SHA-1, SHA-256, SHA-512 |
| `magic_decode.py` | Auto-peel URL → Base64 → Hex layers |
| `jwt_decoder.py` | Decode JWT header & payload (no verify) |

---

## Usage examples

```bash
# Base64
python3 tools/base64_encoder.py -s "flag{123}"
python3 tools/base64_decoder.py -f cipher.b64

# XOR encrypt + brute
python3 tools/xor_encrypt.py -s "flag{lab_ok}" -k 13
python3 tools/xor_custom_brute.py -x 6b616c6a76616c6f52626670 --filter "flag{"

# AES-ECB (16-byte key)
python3 tools/aes_encryptor.py -m ecb -k "ramseverywhere##" -p "secret"
python3 tools/aes_decryptor.py -m ecb -k "ramseverywhere##" -c "<BASE64>"

# AES-CBC (requires 16-byte IV)
python3 tools/aes_encryptor.py -m cbc -k "0123456789abcdef" -i "abcdef9876543210" -p "secret"

# Magic multi-layer decode
python3 tools/magic_decode.py -s "ZmxhZw=="

# Hashes / JWT / Caesar
python3 tools/hash_gen.py -s "password" -a all
python3 tools/jwt_decoder.py -s "eyJhbGciOiJub25lIn0.eyJ1c2VyIjoiYWRtaW4ifQ."
python3 tools/rot13_caesar.py -s "enzfrireljurer" -d
```

Every tool supports:

```bash
python3 tools/<tool>.py -h
```

Practice drills: [`samples/practice.md`](samples/practice.md)

---

## Project layout

```text
ramseverywhere_crypto_lab/
├── ramseverywhere_crypto.py   # interactive launcher
├── pyproject.toml             # packaging → ramseverywhere-crypto
├── requirements.txt
├── LICENSE
├── README.md
├── samples/
│   └── practice.md
└── tools/
    ├── _brand.py              # shared banner & [ramseverywhere] prefix
    ├── _common.py             # shared CLI / file-input helpers
    └── *.py                   # individual tools
```

---

## Concepts this lab reinforces

| Topic | Takeaway |
|-------|----------|
| **Hex / binary** | 1 hex digit = 4 bits; 2 hex digits = 1 byte |
| **Base64** | Encoding for transport — not encryption |
| **XOR** | Same operation encrypts and decrypts; single-byte keys are brute-forceable |
| **AES** | Symmetric block cipher; key length 16/24/32 bytes; CBC needs a 16-byte IV |
| **JWT** | `header.payload.signature` — this toolkit only *decodes* (does not verify) |

---

## Suggested learning path

1. ASCII ↔ hex ↔ binary  
2. Base64 encode / decode  
3. XOR encrypt + single-byte brute force  
4. Multi-layer `magic_decode`  
5. AES-ECB, then AES-CBC with IV  
6. Hashes and JWT for web/CTF workflows  
7. Next project idea: padding-oracle / PadBuster under the same brand  

---

## Requirements

- Python **3.8+**
- [`pycryptodome`](https://pypi.org/project/pycryptodome/) (AES tools)

---

## Disclaimer

This project is intended for **learning**, **CTF competitions**, and **authorized** security assessments. Do not use these tools against systems you do not own or lack explicit permission to test.

---

## Author

**punkkid0** · brand tag **`ramseverywhere`**

- GitHub: [github.com/punkkid0](https://github.com/punkkid0)
- Repository: [punkkid0/ramseverywhere_crypto_lab](https://github.com/punkkid0/ramseverywhere_crypto_lab)

---

## License

Released under the [MIT License](LICENSE).
