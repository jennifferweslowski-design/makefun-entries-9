"""Hot Take entry: one controversial but true line on AI coding agents."""

import os
from pathlib import Path

TAKE = (
    "AI coding agents didn't remove the bottleneck; they moved it to code "
    "review, where a tired human now rubber-stamps 4,000 lines before lunch."
)


def write_entry() -> Path:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    if not 1 <= len(TAKE) <= 199:
        raise ValueError(f"take is {len(TAKE)} characters, cap is 199")
    if "\n" in TAKE or TAKE.count(".") != 1:
        raise ValueError("take must be a single sentence on one line")
    path = target / "entry.txt"
    path.write_text(TAKE + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    write_entry()
