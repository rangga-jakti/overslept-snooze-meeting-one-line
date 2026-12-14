#!/usr/bin/env python3
"""Write one funny excuse for oversleeping.

The turn is investor logic applied to a pillow: nine minutes late
already feels like a loss, so the only rational move is to hold the
position until noon. Panic-selling lands last.
"""

import os
from pathlib import Path

LINE = (
    "I overslept until noon: waking up nine minutes late at 8 "
    "felt like panic-selling."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 120, "the gate allows 1 to 120 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    assert line.startswith("I overslept until noon"), "excuse first"
    assert "nine minutes late at 8" in line, "the specific detail"
    assert line.endswith("felt like panic-selling."), "payoff last"
    assert "noon" in line and "nine" in line, "the escalation stays"
    assert len(line) == 81, "the tightened final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
