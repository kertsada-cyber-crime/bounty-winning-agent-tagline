"""Entry for make.fun's One-Line Pitch Tagline contest.

This script takes the one-sentence pitch stored in TAGLINE.txt (bundled
next to this file) and copies it verbatim into /output/entry.txt, the
location the grader reads. It touches no network, keeps no secrets, uses
no third-party packages and produces no randomness, so repeated runs
always yield exactly the same bytes.
"""

import sys
from pathlib import Path

# The grader invokes: python3 -P -s /bot/main.py, which means this file's
# folder is absent from sys.path and bare relative paths would resolve
# against whatever directory the caller happened to be in. Anchor every
# file lookup to this script's own folder instead, so the entry works no
# matter where it is launched from.
_SCRIPT_DIR = Path(__file__).resolve().parent

_MAX_CHARS = 140
_OUTPUT_DIR = Path("/output")
_OUTPUT_FILE = _OUTPUT_DIR / "entry.txt"


def _check_pitch(line: str) -> str:
    """Make sure the pitch is a non-empty single line within the limit."""
    cleaned = line.strip()
    if not cleaned:
        raise SystemExit("TAGLINE.txt holds no text")
    if len(cleaned) > _MAX_CHARS:
        raise SystemExit(
            f"pitch is {len(cleaned)} characters, above the {_MAX_CHARS} limit"
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise SystemExit("pitch must fit on one line")
    return cleaned


def _load_pitch() -> bytes:
    """Read the pitch from the TAGLINE.txt shipped with this entry.

    Returns the file's raw bytes so the output is a verbatim copy; the
    decoded text is validated separately before anything is written.
    """
    source = _SCRIPT_DIR / "TAGLINE.txt"
    raw = source.read_bytes()
    _check_pitch(raw.decode("utf-8"))
    return raw


def _store_pitch(raw: bytes) -> None:
    """Write the pitch byte-for-byte to the grader's output file."""
    _OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    _OUTPUT_FILE.write_bytes(raw)


def main() -> int:
    raw = _load_pitch()
    assert raw.strip() and b"\n" not in raw.strip(), "pitch failed its own sanity check"
    _store_pitch(raw)
    return 0


if __name__ == "__main__":
    sys.exit(main())
