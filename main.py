#!/usr/bin/env python3
"""Pitch a Game in One Line — writes the chosen pitch to entry.txt.

The pitch: PAPER TRAIL — you are a tax auditor for wizards.
"""
import hashlib
import os
from pathlib import Path

LINE = "PAPER TRAIL: you are a tax auditor for wizards — every receipt is a spell, every audit a duel, and the dragon owes back taxes."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE, "the pitch must be a single line"
    dest.write_bytes(data)
    # Read back and confirm the file holds exactly the intended line.
    written = dest.read_bytes()
    assert written == data, "written bytes differ from the intended line"
    assert hashlib.sha256(written).hexdigest() == hashlib.sha256(data).hexdigest()


if __name__ == "__main__":
    main()
