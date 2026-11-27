#!/usr/bin/env python3
"""
Authorized, offline password-list check for encrypted ZIP archives.

This script tests candidate passwords against an encrypted archive member.
It does not extract files or execute archive contents. Use only with archives
you own or are explicitly authorized to examine.

Limitations: Python's standard zipfile module supports traditional ZipCrypto
but not WinZip AES-encrypted ZIP archives.
"""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path


def check_password(archive: zipfile.ZipFile, password: bytes) -> bool:
    """Return True if password decrypts at least one encrypted file member."""
    encrypted_members = [
        info for info in archive.infolist()
        if not info.is_dir() and info.flag_bits & 0x1
    ]
    if not encrypted_members:
        raise ValueError("The archive contains no encrypted file members.")

    # Read a member to force password validation; do not write it to disk.
    with archive.open(encrypted_members[0], mode="r", pwd=password) as member:
        while member.read(1024 * 1024):
            pass
    return True


def recover_password(archive_path: Path, wordlist_path: Path) -> int:
    """Return process status: 0 found, 1 not found, 2 input/archive error."""
    try:
        with zipfile.ZipFile(archive_path, mode="r") as archive:
            with wordlist_path.open("r", encoding="latin-1") as wordlist:
                for line_number, line in enumerate(wordlist, start=1):
                    candidate = line.rstrip("\r\n")
                    if not candidate:
                        continue
                    try:
                        check_password(archive, candidate.encode("utf-8"))
                    except RuntimeError:
                        # Common zipfile response to an incorrect password.
                        continue
                    except NotImplementedError as exc:
                        print(f"Unsupported ZIP feature/encryption: {exc}", file=sys.stderr)
                        return 2
                    except zipfile.BadZipFile as exc:
                        print(f"Archive/member integrity error: {exc}", file=sys.stderr)
                        return 2
                    print(f"Password match found at wordlist line {line_number}.")
                    print("For security, the candidate password is not displayed.")
                    return 0
        print("No matching password found in the supplied wordlist.")
        return 1
    except (OSError, zipfile.BadZipFile, ValueError) as exc:
        print(f"Unable to process input: {exc}", file=sys.stderr)
        return 2


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check an authorized encrypted ZIP archive against a wordlist."
    )
    parser.add_argument("--archive", required=True, type=Path, help="Path to encrypted ZIP archive")
    parser.add_argument("--wordlist", required=True, type=Path, help="Path to candidate-password text file")
    args = parser.parse_args()

    if not args.archive.is_file():
        parser.error(f"Archive file does not exist: {args.archive}")
    if not args.wordlist.is_file():
        parser.error(f"Wordlist file does not exist: {args.wordlist}")
    return recover_password(args.archive, args.wordlist)


if __name__ == "__main__":
    raise SystemExit(main())
