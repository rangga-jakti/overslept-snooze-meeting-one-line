#!/usr/bin/env python3
"""Write one funny excuse for oversleeping.

The turn is subscription logic applied to sleep: one accidental
click at 7 starts a free trial of retirement, and the trial runs
until 11. The excuse is the click, the payoff is the trial.
"""

import os
from pathlib import Path

LINE = (
    "I overslept until 11 because I accidentally clicked "
    "'Start Free Trial' on retirement at 7:00 AM."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 120, "the gate allows 1 to 120 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    assert line.startswith("I overslept until 11"), "excuse first"
    assert "'Start Free Trial' on retirement" in line, "the turn"
    assert "7:00 AM" in line, "the specific detail"
    assert line.endswith("at 7:00 AM."), "the click time lands last"
    assert "accidentally clicked" in line, "one click did it"
    assert len(line) == 96, "the tightened final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
