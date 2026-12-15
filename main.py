#!/usr/bin/env python3
"""Quick Fix, Three Days Later - one status line entry."""

import os
from pathlib import Path

STATUS_LINE = (
    "Day 3 status: the one-line fix is done, along with the other 4,000 "
    "lines it was apparently holding up like a load-bearing typo."
)


def resolve_output_path() -> Path:
    """Return the entry path, honouring $MAKEFUN_OUTPUT_DIR when set."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    output_dir = Path(configured) if configured else Path("/output")
    return output_dir / "entry.txt"


def validate_status_line(line: str) -> str:
    """Enforce the gate: one line, 1-280 characters, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("status line must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("status line must be 1-280 characters")
    if not line.strip():
        raise ValueError("status line must not be only whitespace")
    return line


def main() -> None:
    line = validate_status_line(STATUS_LINE)
    output_path = resolve_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
