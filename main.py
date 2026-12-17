#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

Writes one deterministic line (at most 120 characters) to
/output/entry.txt: the funniest text a grandma would send.

The joke is a tiny scene with two stacked punchlines. Grandma texts
the family group chat, proud as anything, that she won cash and three
phone numbers at bingo. Then the kicker: Grandpa, still very much
alive and listening, offers his congratulations through gritted
teeth. Her mischief, his jealousy, one read, done.

Standard library only, no network, no randomness, no clock, so every
run writes exactly the same bytes.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Dear, I won $20 and three phone numbers at bingo. "
    "Your grandfather says congratulations through his teeth."
)

MAX_CHARS = 120


def check_gate(line: str) -> None:
    """Fail loudly if the line would break the competition gate.

    The gate wants UTF-8 text of 1 to 120 characters, a single line,
    not only white space. Checking here means a careless future edit
    of LINE can never silently ship an invalid entry.
    """
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, max {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def output_dir() -> Path:
    """Pick the grader's output directory, with local fallbacks.

    Order: an explicit argv path, then OUTPUT_DIR, then /output.
    The grader mounts /output, so that is the normal path; the
    fallbacks only help when running the entry by hand.
    """
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def write_entry(target_dir: Path) -> Path:
    """Write entry.txt into target_dir and return its path."""
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        target_dir = Path("output")
        target_dir.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    entry_path = target_dir / "entry.txt"
    entry_path.write_bytes(payload)
    return entry_path


def main() -> int:
    check_gate(LINE)
    write_entry(output_dir())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
