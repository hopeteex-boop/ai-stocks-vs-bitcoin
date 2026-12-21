#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out — make.fun entry."""

import os
import re
import stat
from pathlib import Path

LINE = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "every prompt pays rent to their servers, while Bitcoin needs "
    "a richer buyer to pay you anything."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180

# Words that would soften the call into a hedge.
HEDGING_WORDS = {
    "maybe",
    "might",
    "could",
    "likely",
    "probably",
    "perhaps",
    "possibly",
    "potentially",
    "if",
    "unless",
    "depends",
    "uncertain",
}


def validate(line: str) -> None:
    assert line, "the call must say something"
    assert line == line.strip(), "no padded conviction"
    assert "\n" not in line and "\r" not in line, "one line only"
    assert "  " not in line, "no double spaces"
    assert 1 <= len(line) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"
    assert line.isascii(), "plain English, no exotic characters"
    assert line[-1] in ".!?", "end the call like you mean it"

    # Commit to a side: name both assets, state the winner, give the horizon.
    assert "AI stocks" in line, "name AI stocks"
    assert "Bitcoin" in line, "name Bitcoin"
    assert "will outperform" in line, "commit: one side will outperform"
    assert "next 12 months" in line, "state the 12-month horizon"

    words = set(re.findall(r"[a-z']+", line.lower()))
    hedges = words & HEDGING_WORDS
    assert not hedges, f"no hedging: {sorted(hedges)}"


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
