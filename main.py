"""Vibe Check entry: one line naming the vibe of our codebase."""

import os

LINE = (
    "Our codebase is a house where every room was renovated by a different "
    "landlord, the fuse box is labelled in pencil, and utils_final2.py is "
    "somehow load-bearing."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and LINE.endswith(".")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
