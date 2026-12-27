"""Houseplant excuse: petty, wounded, and formally resigning."""
from pathlib import Path

line = "I survived your singing and the cat; two weeks of your cousin 'checking in' from the doorway was where I drew the line."
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
