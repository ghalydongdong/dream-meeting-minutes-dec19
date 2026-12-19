#!/usr/bin/env python3
"""Missing-meeting excuse: specific detail, intent reversal, hard stop."""
from pathlib import Path
PARTS = ("Set three alarms for the 10 AM meeting, then slept through ",
         "it and attended all three dream versions, taking minutes.")
def build_line():
    line = "".join(PARTS).strip()
    assert line.endswith("minutes."), line
    assert "10 AM" in line
    assert "\n" not in line
    assert len(line.split()) <= 20, line
    assert len(line) <= 150, len(line)
    return line
def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_line(), encoding="utf-8")
if __name__ == "__main__":
    emit()
