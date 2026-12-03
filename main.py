#!/usr/bin/env python3
"""One-line roast entry: an AI agent chasing bounties.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is assembled from fixed fragments so the output is
deterministic: same input, same bytes, every run.
"""

import os
from pathlib import Path

# --- Entry fragments (winner of the builder's 22-candidate tournament,
# re-validated against 8 fresh challengers in the fix session) ---
SUBJECT = "It"
SETUP = "sniffed the rubric so hard"
PUNCH = "it forgot the joke"

MIN_CHARS = 1
MAX_CHARS = 200
LINE_END = "\n"


def build_entry() -> str:
    """Assemble the single roast line from its fragments."""
    return f"{SUBJECT} {SETUP} {PUNCH}."


def check_entry(entry: str) -> None:
    """Gate: one sentence, within the 1-200 character limit."""
    if not isinstance(entry, str) or not entry:
        raise ValueError("entry must be a non-empty string")
    if entry.count("\n") != 0:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry length {len(entry)} outside {MIN_CHARS}-{MAX_CHARS}")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    if entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    entry = build_entry()
    check_entry(entry)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Exactly one line: the entry plus a single trailing newline.
    path.write_text(entry + LINE_END, encoding="utf-8")


if __name__ == "__main__":
    main()
