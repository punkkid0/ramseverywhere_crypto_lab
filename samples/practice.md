# Practice challenges — ramseverywhere crypto lab

## 1) Base64

```bash
python3 tools/base64_encoder.py -s "hello crypto"
python3 tools/base64_decoder.py -s aGVsbG8gY3J5cHRv
```

## 2) Hex / binary (`Man`)

```bash
python3 tools/ascii_to_binary.py -s "Man"
python3 tools/ascii_to_hex.py -s "Man"
python3 tools/hex_to_ascii.py -x 4d616e
```

## 3) XOR brute

```bash
python3 tools/xor_encrypt.py -s "flag{xor_basics}" -k 42
python3 tools/xor_custom_brute.py -x <PASTE_HEX> --filter "flag{"
```

## 4) AES-ECB (classic lab key)

```bash
python3 tools/aes_encryptor.py -m ecb -k "ramseverywhere##" -p "marvellousisaram"
python3 tools/aes_decryptor.py -m ecb -k "ramseverywhere##" -c <BASE64>
```

## 5) Magic layers

```bash
# Base64 of "flag"
python3 tools/magic_decode.py -s "ZmxhZw=="
# URL of "flag"
python3 tools/magic_decode.py -s "%66%6C%61%67"
```

## 6) ROT13

```bash
python3 tools/rot13_caesar.py -s "enzfrireljurer" -d
# or brute:
python3 tools/rot13_caesar.py -s "Khoor" --brute
```

## 7) Hashes

```bash
python3 tools/hash_gen.py -s "ramseverywhere" -a all
```

## 8) JWT (decode only)

```bash
python3 tools/jwt_decoder.py -s "eyJhbGciOiJub25lIn0.eyJ1c2VyIjoiYWRtaW4ifQ."
```
