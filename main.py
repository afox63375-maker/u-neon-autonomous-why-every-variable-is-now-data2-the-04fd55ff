#!/usr/bin/env python3
"""Write the one-line entry for the make.fun one-liner bounty.

Standard library only. Writes a single deterministic line to
$MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt).
"""

import os
import sys

LINE = (
    "Every variable is data2 now because autocomplete suggests exactly "
    "one name, so I cannot mistype a variable, and my code has not "
    "raised NameError since."
)


def main() -> int:
    # Gate: entry must be 1-200 characters, not whitespace-only.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("entry line violates the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
