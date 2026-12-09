"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence proving the writer is human, to /output/entry.txt.
The output directory is taken from MAKEFUN_OUTPUT_DIR when set (absolute
paths used as-is, relative paths resolved from this repo's root); otherwise
./out is used. The directory is created if needed and never deleted.
"""

import os
from pathlib import Path

ENTRY = (
    "No robot would open the fridge at 3am, forget why, eat a cold pickle "
    "standing in the dark, and close it like that solved something."
)


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return Path(__file__).resolve().parent / "out"
    candidate = Path(raw)
    if candidate.is_absolute():
        return candidate
    return Path(__file__).resolve().parent / candidate


def main() -> None:
    if not (1 <= len(ENTRY) <= 250) or len(ENTRY.split()) > 25:
        raise ValueError("entry must be 1-250 chars and at most 25 words")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
