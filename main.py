#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty to /output/entry.txt."""

import sys
from pathlib import Path

ENTRY = "You promoted your nephew to 'Head of Synergy' while I trained him to use the calendar, so congrats on hiring a successor who needs a booster seat."
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Validate the gate rules: 1-200 chars, non-blank, no control chars, UTF-8."""
    if not text or not text.strip():
        raise ValueError("entry must be non-blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"entry length {len(text)} characters is outside the allowed 1-200 range"
        )
    bad = [ch for ch in text if ord(ch) < 32 or ord(ch) == 127]
    if bad:
        raise ValueError(
            f"entry must not contain control characters (found {len(bad)})"
        )
    # Ensure the text is encodable as UTF-8 and round-trips exactly.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")


def main() -> int:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("read-back verification failed: content mismatch")
    print(f"Wrote to {OUTPUT_PATH}: {written}")
    print(f"Character count: {len(written)} (limit 1-200)")
    print(f"UTF-8 byte count: {len(written.encode('utf-8'))}")
    print("Read-back verification: exact match, no trailing newline added.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
