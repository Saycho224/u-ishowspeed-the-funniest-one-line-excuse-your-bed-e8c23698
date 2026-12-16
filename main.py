#!/usr/bin/env python3
"""Write the one-line bed excuse entry for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "I'm not holding you hostage, I'm HR: my sheets filed a performance "
    "review saying you drooled through the night shift and still missed "
    "your rest quota."
)


def main() -> None:
    # Gate guard: exactly one non-empty line, at most 280 characters.
    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single non-empty line")
    if len(ENTRY) > 280:
        raise ValueError("entry must be at most 280 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
