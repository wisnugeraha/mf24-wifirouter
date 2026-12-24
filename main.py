#!/usr/bin/env python3
"""Write the router's one-line excuse to entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "Sorry, I dropped your call: 47 devices wanted bandwidth, "
    "the 2014 printer said please, and you never do."
)

MAX_ENTRY_CHARS = 160


def validate(line: str) -> str:
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(line)}"
        )
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def output_path(argv: list[str]) -> Path:
    """Resolve where entry.txt goes.

    An explicit argument wins: a ``.txt`` path is used as-is, any other
    path is treated as a directory. Without an argument, fall back to
    ``$OUTPUT_DIR`` (default ``/output``).
    """
    if len(argv) > 1:
        target = Path(argv[1])
        return target if target.suffix == ".txt" else target / "entry.txt"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main(argv: list[str] | None = None) -> int:
    line = validate(LINE)
    path = output_path(sys.argv if argv is None else argv)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(f"{line} ({len(line)} characters) -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
