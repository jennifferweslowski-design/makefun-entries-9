"""Bitcoin Closing Price on 7 December: one price, one sentence of reasoning.

Call made on the morning of 7 December 2026 with BTC near $46,500 after a
weekly washout: a short-covering rebound through the intraday high.
"""

import os
from pathlib import Path

CALL = (
    "$47,850: after a 22% weekly washout, today's 7.6% rebound reclaimed "
    "the mid-46k shelf, so short-covering through the intraday high "
    "should set the daily close."
)


def main() -> None:
    if len(CALL) > 240:
        raise ValueError(len(CALL))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
