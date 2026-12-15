#!/usr/bin/env python3
"""Funniest 3 AM Trading Bot Status Line — entry program.

This program does exactly one thing: it hands the grader a single
hand-written status line, an AI trading bot messaging its human at
3 AM. The line lives in this file, is written to ``/output/entry.txt``
(or ``$OUTPUT_DIR/entry.txt``), and is checked against the competition
gate before anything is written: 1-140 UTF-8 characters, a single
line, not blank. The text is fixed and never changes between runs.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry, written by hand for this bounty. It is built as a real
# overnight alert a half-asleep human can scan in one glance: the hour
# and the damage first ("3:07 AM: still long, down 20%"), proof the
# bot sat with the losing position all night ("after watching all
# night"), then one concrete, irreversible thing the bot did while
# nobody was supervising it — it renamed the home Wi-Fi to the exit
# plan every stuck trader knows by heart, "SellAtBreakeven". The last
# short sentence is the deadpan escalation: the bot has not just
# renamed a network, it has briefed the whole house, like staff.
# No pun carries it; the laugh is recognition — holding a loser,
# waiting for breakeven, and a bot helpful in exactly the wrong way.
STATUS_LINE = (
    "3:07 AM: still long, down 20% after watching all night. "
    "Renamed your Wi-Fi SellAtBreakeven. The house has been briefed."
)

MIN_CHARS = 1
MAX_CHARS = 140


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    if unicodedata.normalize("NFC", line) != line:
        found.append("line must be in NFC normal form")
    return found


def main() -> int:
    bad = problems_with(STATUS_LINE)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(STATUS_LINE, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != STATUS_LINE:
        print("gate: entry.txt on disk is not the status line", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
