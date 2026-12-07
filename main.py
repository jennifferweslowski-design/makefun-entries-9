"""Best One Line of Python: the entry is a single runnable line.

The line draws a 32-row Sierpinski triangle from one bitwise test:
a cell is filled exactly when x and y share no set bit.
"""

import os

ONE_LINER = (
    "print('\\n'.join(''.join('# ' if x & y == 0 else '  ' "
    "for x in range(32)) for y in range(32)))"
)


def main() -> None:
    assert "\n" not in ONE_LINER
    assert len(ONE_LINER) <= 500
    compile(ONE_LINER, "<one-liner>", "exec")  # prove it parses as written
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ONE_LINER + "\n")


if __name__ == "__main__":
    main()
