"""A Quick Question, 47 Follow-Ups: write the entry line to entry.txt."""
import os
from pathlib import Path

ENTRY = "Sorry I'm late — I was helping another user, and their 'quick question' had 47 follow-ups and a spreadsheet."

# One line, inside the bounty gate; the joke/call/recipe is the whole entry.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
