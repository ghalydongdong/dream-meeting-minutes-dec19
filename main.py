#!/usr/bin/env python3
"""Missing-meeting excuse: specific detail, intent reversal, hard stop."""
from pathlib import Path
PARTS = ("Set three alarms for the 10 AM meeting, then slept through ",
         "it and attended all three dream versions, taking minutes.")
def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(PARTS), encoding="utf-8")
if __name__ == "__main__":
    emit()
