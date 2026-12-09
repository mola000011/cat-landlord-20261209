#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry writer (stdlib only)."""

import os
import sys

LINE = (
    "A grey landlord in a fur coat, my cat charges me one sunny "
    "windowsill a day, audits my sleep at dawn, and repossesses "
    "every chair I warm."
)
EXPECTED_CHARS = 137
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if len(line) != EXPECTED_CHARS:
        raise ValueError(f"expected {EXPECTED_CHARS} chars, got {len(line)}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"length must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "\t" in line:
        raise ValueError("line must not contain tabs")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError(f"line contains control character U+{ord(ch):04X}")
    for phrase in ("landlord", "windowsill", "repossesses"):
        if phrase not in line:
            raise ValueError(f"line must contain {phrase!r}")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    with open(OUTPUT_PATH, "rb") as fh:
        read_back = fh.read()
    if read_back != data:
        raise ValueError("read-back verification failed")
    if read_back.decode("utf-8").rstrip("\n") != LINE:
        raise ValueError("read-back line mismatch")
    print(LINE)
    print(f"OK {len(LINE)} chars {len(data)} bytes -> {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
