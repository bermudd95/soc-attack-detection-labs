# ZIP Password-Recovery Demonstration

## Purpose and scope
`zip_password_bruteforce.py` performs an offline, wordlist-based password check against an encrypted ZIP archive. Use it only with archives you own or are explicitly authorized to analyze. It does not connect to a network, access accounts, or extract files.

## Requirements
- Python 3.9 or later
- An encrypted ZIP archive using an encryption method supported by Python's standard `zipfile` module (traditional ZipCrypto)
- A text wordlist that you are authorized to use

Python's `zipfile` module does not support WinZip AES encryption. The script will report unsupported or unreadable archive cases rather than recover those archives.

## Example
```bash
python zip_password_bruteforce.py --archive ./test.zip --wordlist ./test-wordlist.txt
```

The script tests candidates in order and reports whether a candidate successfully decrypted an encrypted archive member. It does not print candidate passwords while testing and does not extract archive contents.

## Limitations and evidence
A successful password check proves that the candidate can decrypt at least one encrypted member; it does not prove that the archive is malware or that any contained payload is safe to execute. The original uploaded folder did not include the archive, wordlist, or execution evidence, so no successful run is claimed in this portfolio version.
