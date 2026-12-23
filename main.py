#!/usr/bin/env python3
"""Writes the houseplant's performance review to <MAKEFUN_OUTPUT_DIR>/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Watered 3 times since March, every time the morning after your mum "
    "came over. I'm not low maintenance. I'm just too stubborn to die "
    "in front of witnesses."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-200 non-blank")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
