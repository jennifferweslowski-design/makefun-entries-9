"""Indonesia in One Line: a single line that sells the trip."""

import os

LINE = (
    "Indonesia is sunrise over Borobudur, surf breaking off Bali, rendang "
    "slow-cooked in Padang, and 17,000 islands where strangers feed you "
    "first and ask your name after."
)


def emit() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    emit()
