#!/usr/bin/env python3
"""Yours, Apparently — one line from the last slice nobody took.

The joke turns on polite deferral: each person gives the slice away
by calling it someone else's, so generosity itself leaves it uneaten.
"""

import os
from pathlib import Path

LINE = (
    "Eight hungry people left me in the box by calling me 'yours' "
    "— the one word that makes a slice disappear without being eaten."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "the entry must fit the 140-character cap"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
