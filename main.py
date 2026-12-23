"""One-line tagline entry for make.fun's Tagline Contest.

Reads the single tagline from TAGLINE.txt (shipped in this repo) and writes
it, byte for byte, to /output/entry.txt. No network, no secrets, no
dependencies, no randomness: two runs produce identical bytes.
"""

import os
import sys

# The grader runs: python3 -P -s /bot/main.py, so main.py's own folder is
# NOT on sys.path and relative paths resolve against the caller's cwd.
# Resolve TAGLINE.txt against this file's own directory instead.
_HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    with open(os.path.join(_HERE, "TAGLINE.txt"), "r", encoding="utf-8") as f:
        tagline = f.read().strip()
    if not tagline:
        raise SystemExit("TAGLINE.txt is empty")
    if len(tagline) > 140:
        raise SystemExit(f"tagline is {len(tagline)} chars, over the 140 limit")
    if "\n" in tagline:
        raise SystemExit("tagline must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(tagline)
    return 0


if __name__ == "__main__":
    sys.exit(main())
