#!/usr/bin/env python3
"""One Word, First Thought — entry program.

Writes exactly one word, the first word that came to mind, to
/output/entry.txt. No input is read, no network is used, no second
draft: the word is fixed in this file and written verbatim.
"""

import os
import sys

WORD = "defenestration"

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 24
# characters, not only white space, and the judge weighs "exactly one
# word" first. Enforce all of it here so a bad write fails loudly
# instead of shipping a silent invalid entry.
MIN_CHARS = 1
MAX_CHARS = 24


def validate(text: str) -> None:
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text.split()) != 1:
        raise ValueError("entry is not exactly one word")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")


def main() -> int:
    try:
        validate(WORD)
    except ValueError as exc:
        print(f"invalid word: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Round-trip check: re-read the file and confirm it is byte-for-byte
    # the word we meant to write.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    try:
        validate(written)
    except ValueError as exc:
        print(f"written entry failed validation: {exc}", file=sys.stderr)
        return 1
    if written != WORD:
        print("written entry differs from the intended word", file=sys.stderr)
        return 1
    print(f"wrote {len(written)}-character entry to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
