import os
from pathlib import Path

ENTRY = "It sniffed the rubric so hard it forgot the joke."


def validate(entry):
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(entry)}")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return entry


def main():
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(validate(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
