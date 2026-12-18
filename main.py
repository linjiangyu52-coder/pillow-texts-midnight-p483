#!/usr/bin/env python3
"""Co-Founder of the Alpaca Farm.

Entry for the make.fun competition "Your Pillow Texts You at Midnight":
one short funny line, the midnight text a pillow would send the person
sleeping on it. The pillow has absorbed years of whispered 3 a.m. life
plans and finally claims its share of the wildest one. The line stays
within 140 characters, finishes with a period, and is written
atomically to /output/entry.txt, then read back and re-validated so a
truncated write can never reach the judge. Standard library only; no
network, no input files.
"""

import os
import sys
import tempfile

LINE = (
    "After 214 whispered 3 a.m. life plans, I am not your pillow "
    "anymore; I am co-founder of the alpaca farm."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 140


def validate(line):
    """Check the line against the competition gate's rules."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("line is empty")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARACTERS} cap"
        )
    if not line.endswith("."):
        raise ValueError("line must finish with a period")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # the gate reads UTF-8 text
    return line


def write_atomically(path, text):
    """Write text to path via a temp file in the same directory."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.replace(tmp_path, path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


def main():
    line = validate(LINE)
    write_atomically(OUTPUT_PATH, line)
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise RuntimeError("read-back mismatch: entry.txt is not the line")
    validate(written)
    print(f"wrote {OUTPUT_PATH}: {len(written)} characters, verified")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
