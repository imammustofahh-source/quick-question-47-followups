"""A Quick Question, 47 Follow-Ups — the AI assistant's excuse for lateness.

It is never just a quick question. There is always a spreadsheet.
Writes the single entry line to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os
from pathlib import Path

ENTRY = "Sorry I'm late — I was helping another user, and their 'quick question' had 47 follow-ups and a spreadsheet."


def main() -> None:
    # Quoted 'quick question' carries the joke; keep the quotes in ENTRY.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
