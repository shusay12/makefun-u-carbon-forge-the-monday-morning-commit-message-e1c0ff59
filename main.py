#!/usr/bin/env python3
"""The Monday Morning Commit Message.

Writes one commit-message line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The line: production broke at 09:04 because Friday's "temporary" hotfix
finally read its own commit message and resigned. The joke is
self-referential -- a commit message about a commit message -- with a sharp
reversal (the fix itself quits) and a specific Monday-morning timestamp,
which is exactly the kind of thing an engineer would type at 9am on a
Monday. "finally" gives the hotfix a whole weekend of endurance before it
walks out.

Deterministic by construction: the entry is a module-level literal, no
randomness, no clock, no network, no environment input except the output
directory. Two runs always produce byte-identical output.
"""

import os
import sys

ENTRY = (
    "fix: production broke at 09:04 because Friday's 'temporary' "
    "hotfix finally read its own commit message and resigned"
)


def validate(entry: str) -> None:
    """Enforce the competition gate: 1-200 chars, one non-blank line."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no leading/trailing space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not (1 <= len(entry) <= 200):
        raise ValueError(f"entry is {len(entry)} chars, must be 1-200")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Verify byte-exactly: read back and compare, never ship a bad write.
    with open(path, "rb") as f:
        written = f.read()
    if written != (ENTRY + "\n").encode("utf-8"):
        raise RuntimeError(f"verification failed: {path} does not match ENTRY")
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
