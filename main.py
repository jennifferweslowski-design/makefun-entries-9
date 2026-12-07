"""Viral AI One-Line Jokes: one original joke, one line."""

import os
from pathlib import Path

JOKE = (
    "My AI assistant said it needed more context, so I gave it my whole "
    "life story; it summarized me as 'user has a problem with boundaries.'"
)


def main() -> None:
    if len(JOKE) > 280 or "\n" in JOKE:
        raise ValueError("joke must be one line of at most 280 characters")
    if not JOKE.endswith(".'"):
        raise ValueError("joke should land on a full stop")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
