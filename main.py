#!/usr/bin/env python3
"""Write one funny excuse for oversleeping.

The turn is a meeting that the snooze button wins: 47 specific
minutes of negotiation, and the official record of that meeting
is nothing but snoring. The payoff word lands last.
"""

import os
from pathlib import Path

LINE = (
    "The snooze button and I had a 47-minute meeting; "
    "it won, and the minutes are just my snoring."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 120, "the gate allows 1 to 120 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The excuse names the culprit and the exact length of the loss.
    assert line.startswith("The snooze button"), "culprit first"
    assert "47-minute meeting" in line, "the specific detail"
    # Meeting minutes become snoring: the fresh turn, payoff last.
    assert line.endswith("the minutes are just my snoring."), "payoff last"
    assert len(line) == 93, "the tightened final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
