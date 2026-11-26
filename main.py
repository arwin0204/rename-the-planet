#!/usr/bin/env python3
"""Rename the Planet -- make.fun entry (program/v1).

One line, under 200 characters: a funny new name for a planet
of our solar system, plus the why, in a single breath.

The entry text is a fixed constant, so the program is fully
deterministic: no network, no randomness, no clock, no secrets.
It writes only into the grader's output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output) and never into
this repository, which the grader mounts read-only.
"""

import os
import sys

# The entry: Jupiter's Great Red Spot has raged for centuries,
# so the planet earns a name that holds a grudge.
ENTRY = (
    "Rename Jupiter 'The Grudge Holder' because its Great Red Spot "
    "has been the same storm for 400 years and it still won't let it go."
)

MAX_CHARS = 200
ENTRY_FILENAME = "entry.txt"


def resolve_output_dir() -> str:
    """Where the grader expects the entry file."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def entry_path() -> str:
    """Full path of the file the gate reads."""
    return os.path.join(resolve_output_dir(), ENTRY_FILENAME)


def validate(text: str) -> str:
    """Return the entry text, or fail loudly if it is out of bounds."""
    cleaned = text.strip()
    if not cleaned:
        print("entry is only whitespace", file=sys.stderr)
        raise SystemExit(1)
    if len(cleaned) > MAX_CHARS:
        print(
            f"entry is {len(cleaned)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        raise SystemExit(1)
    return cleaned


def write_entry() -> int:
    """Write the entry text with no trailing newline and report it."""
    text = validate(ENTRY)
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # No trailing newline: the file holds exactly the entry text,
    # so the gate counts exactly len(ENTRY) characters.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


def main() -> int:
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main())
