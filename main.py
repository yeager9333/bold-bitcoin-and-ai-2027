#!/usr/bin/env python3
"""Emit the one-line 2027 Bitcoin-and-AI prediction.

Reads entry.txt from beside this script, checks it is a single short
text line, and writes an identical copy to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; no network, no randomness, no clock.
"""

import hashlib
import os
import sys
from pathlib import Path

MAX_LINE_CHARS = 180
MAX_BYTES = 1024 * 1024
SOURCE_NAME = "entry.txt"


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def read_prediction():
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    if not source.is_file():
        fail("missing " + SOURCE_NAME + " next to main.py")
    raw = source.read_bytes()
    if len(raw) > MAX_BYTES:
        fail(SOURCE_NAME + " is over the 1 MiB limit")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        fail(SOURCE_NAME + " is not valid UTF-8 text")
    lines = text.splitlines()
    if len(lines) != 1 or not lines[0].strip():
        fail(SOURCE_NAME + " must hold exactly one non-empty line")
    if len(lines[0]) > MAX_LINE_CHARS:
        fail("prediction line is over 180 characters")
    return raw


def write_copy(raw):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    written = target.read_bytes()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(raw).hexdigest():
        fail("copied entry.txt does not match the source byte for byte")
    print("wrote " + str(target) + " (" + str(len(raw)) + " bytes)")


def main():
    raw = read_prediction()
    write_copy(raw)


if __name__ == "__main__":
    main()
