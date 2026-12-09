"""Write the late-again excuse line to entry.txt.

Stdlib only. The grader runs this as ``python3 -P -s main.py`` in a
bare python:3.13 image, so the output path comes from
MAKEFUN_OUTPUT_DIR with a fallback next to this script.
"""

import os
from pathlib import Path

LINE = (
    "Traffic was fine \u2014 it was my bed that refused to let me go, "
    "and honestly, I did not fight it."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent


def main() -> None:
    text = LINE.strip()
    # The brief allows one sentence under 140 characters.
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") <= 1, "entry must be one sentence"
    assert len(text) < 140, f"entry is {len(text)} chars, not under 140"
    out = output_dir() / "entry.txt"
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
