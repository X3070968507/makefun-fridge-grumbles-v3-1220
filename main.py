#!/usr/bin/env python3
"""Write one fridge complaint line to entry.txt."""

import os
import tempfile
from pathlib import Path

LINE = (
    "You open me at 2 AM for 'just water,' then eat the cheese I was "
    "saving for your dignity \u2014 I'm a fridge, not an accomplice."
)

MAX_CHARS = 139


def validate(line: str) -> str:
    """Return the line if it is a single non-empty line within the limit."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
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
        os.replace(tmp_name, output_dir / "entry.txt")
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise


if __name__ == "__main__":
    main()
