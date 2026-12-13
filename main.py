#!/usr/bin/env python3
"""Stick one warm, funny bathroom-mirror note into /output/entry.txt, gate-checked."""
import os
import sys

NOTE = "Last slice of cake's behind the lettuce — your brother's had 3. I hid it from him, not you. Love, Mum"


def guard(text):
    """Enforce the sealed gate: UTF-8 text, 1-140 characters, a single line."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    note = guard(NOTE)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
