#!/usr/bin/env python3
"""Rename the Planet -- make.fun entry (program/v1).

Writes one line (under 200 characters) to the grader's output
directory: a funny new name for a planet of our solar system,
plus the why, in a single breath.

Deterministic: the entry text is a fixed constant. No network,
no randomness, no clock, no environment secrets. The output path
comes from MAKEFUN_OUTPUT_DIR when the harness sets it, else
/output (the path the kit's gate reads); it is never written
into this repository, which the grader mounts read-only.
"""

import os
import sys

ENTRY = (
    "Rename Jupiter 'The Grudge Holder' because its Great Red Spot "
    "has been the same storm for 400 years and it still won't let it go."
)

MAX_CHARS = 200
ENTRY_FILENAME = "entry.txt"


def output_dir() -> str:
    """Grader output directory: harness env var first, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out = os.path.join(output_dir(), ENTRY_FILENAME)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        # No trailing newline: the file holds exactly the entry text,
        # so the gate counts exactly len(ENTRY) characters.
        fh.write(text)
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
