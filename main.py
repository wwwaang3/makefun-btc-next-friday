"""Deterministic entry generator for the Bitcoin Next Friday bounty."""

import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_CHARS = 160

CALL = (
    "Bitcoin prints $45,420 on Friday, Dec 18, as Bank of Japan rate-hike risk "
    "toward 1.5% unwinds yen carry trades."
)


def build_entry() -> str:
    """Validate and return the single-line price call for entry.txt."""
    text = CALL.strip()
    if not text or not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Entry length {len(text)} out of bounds 1..{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newlines")
    return text


def output_path() -> Path:
    """Resolve the target entry file inside MAKEFUN_OUTPUT_DIR or /output."""
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    out_dir = Path(raw_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    """Write the validated entry text deterministically as UTF-8."""
    entry = build_entry()
    output_path().write_bytes(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
