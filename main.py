#!/usr/bin/env python3
"""Emit the Bitcoin Prediction entry for make.fun.

The entry lives in entry.txt next to this file. This script only
carries it over: it confirms the file is one line of UTF-8 text no
longer than 280 characters, then writes the exact same bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt by default).
"""

import os
import sys

LIMIT = 280
FILENAME = "entry.txt"


def die(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, FILENAME)
    if not os.path.isfile(src):
        die("entry.txt missing next to main.py")
    with open(src, "rb") as handle:
        blob = handle.read()
    try:
        text = blob.decode("utf-8")
    except UnicodeDecodeError:
        die("entry.txt is not valid UTF-8")
    if text.startswith("\ufeff"):
        die("entry.txt must not start with a UTF-8 byte-order mark")
    if not text.strip():
        die("entry is empty")
    if "\n" in text or "\r" in text:
        die("entry must be a single line")
    if len(text) > LIMIT:
        die("entry is %d characters, limit is %d" % (len(text), LIMIT))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, FILENAME), "wb") as handle:
        handle.write(blob)


if __name__ == "__main__":
    main()
