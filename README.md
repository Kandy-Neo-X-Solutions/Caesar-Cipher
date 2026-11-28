# Caesar Cipher


Two small Python scripts that encrypt and decrypt text with the [Caesar cipher](https://en.wikipedia.org/wiki/Caesar_cipher).

## How it works

The Caesar cipher shifts every letter of a message a fixed number of positions along the alphabet. This number is the key. The alphabet wraps around, so with a key of 3, `A` becomes `D` and `Z` becomes `C`.

Decryption shifts the letters back by the same key.

## Files

| File | Description |
|---|---|
| `Caesar_encrypt.py` | Encrypts a message |
| `Caesar_decrypt.py` | Decrypts a message |

## Requirements

- Python 3
- No third-party libraries

## Usage

Run the script you need from the project folder. It will ask for a message and a key. The key must be an integer.

> Depending on your system, the command may be `python` or `python3`.

### Encrypt

```text
$ python Caesar_encrypt.py
Enter message to encrypt: HELLOWORLD
Enter key: 3
KHOORZRUOG
```

### Decrypt

```text
$ python Caesar_decrypt.py
Enter message to decrypt: KHOORZRUOG
Enter key: 3
HELLOWORLD
```

## Limitations

- Only uppercase Latin letters (`A`–`Z`) are supported.
- Lowercase letters, spaces, digits, punctuation and non-Latin characters are not preserved. They are turned into uppercase Latin letters, so the original message may not be recoverable. For example, `HELLO WORLD` is decrypted as `HELLOTWORLD`.

## Security note

This is a learning project. The Caesar cipher has only 26 possible shifts and is easy to break, so do not use it to protect real data.
