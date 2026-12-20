#!/usr/bin/env python3
"""Write one fridge complaint line to entry.txt."""

import os
import tempfile
import unicodedata
from pathlib import Path

LINE = (
    "At 2 AM you open me for 'just water,' then eat shredded cheese by "
    "the handful in my light \u2014 I'm a fridge, not an accomplice."
)

MAX_CHARS = 139


def validate(line: str) -> str:
    """Return the line if it is a single non-empty line within the limit."""
    # Normalize so the character count matches what a grader reads back.
    cleaned = unicodedata.normalize("NFC", line).strip()
    if not cleaned:
        raise ValueError("entry line must not be empty")
    if any(unicodedata.category(ch) == "Cc" for ch in cleaned):
        raise ValueError("entry must be a single line without control characters")
    if "  " in cleaned:
        raise ValueError("entry must not contain doubled spaces")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {MAX_CHARS}")
    return cleaned


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, output_dir / "entry.txt")
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise


if __name__ == "__main__":
    main()
