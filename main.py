#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — entry program.

Writes a single deadpan commit message to /output/entry.txt.
Deterministic: the same line every run, no input, no network, no randomness.
"""
import os

LINE = "refactor: small cleanup (214 files, +3,102/-2,987, nothing to see here)"

# Judge's gate: 1-140 UTF-8 characters, a single line. Fail loudly
# instead of silently writing an entry the grader would reject.
MAX_CHARS = 140


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-blank line")
    out_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: a partial or mangled write must fail loudly
    # instead of shipping a truncated entry to the grader.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match LINE after write")

if __name__ == "__main__":
    main()
