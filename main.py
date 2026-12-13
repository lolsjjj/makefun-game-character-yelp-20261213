#!/usr/bin/env python3
"""Publish the one-line Yelp review entry for the make.fun bounty.

The review text lives in entry.txt next to this script. This program
validates it against the contest gate (UTF-8, 1-199 characters, not
only whitespace) and copies it, byte for byte, into the output
directory named by MAKEFUN_OUTPUT_DIR (default /output). The source
tree may be mounted read-only, so nothing is ever written beside
this script.
"""

import os
import shutil
import sys

MAX_CHARS = 199


def load_review(path):
    """Read entry.txt and return its raw bytes after gate checks."""
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")  # raises UnicodeDecodeError if invalid
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, without line breaks")
    return raw


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dest = os.path.join(out_dir, "entry.txt")

    payload = load_review(source)

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)

    with open(dest, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("copied entry does not match the source bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
