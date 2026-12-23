#!/usr/bin/env python3
"""Write a one-word Wi-Fi speed verdict with a short punchy note."""

import os
from pathlib import Path

WORD = "Medieval"
NOTE = "A monk is hand-copying my homepage."


def entry_text() -> str:
    text = f"{WORD}. {NOTE}"
    assert " " not in WORD, "the verdict must be a single word"
    assert len(NOTE.split()) <= 8, "note must be eight words or fewer"
    assert len(NOTE) <= 100, "note must be 100 characters or fewer"
    assert 1 <= len(text) <= 180, "entry must fit the 180-character gate"
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
