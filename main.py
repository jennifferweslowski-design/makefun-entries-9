"""One Line, One Excuse: why the studio delayed its biggest game again."""

import os

EXCUSE = (
    "We are delaying again: the final boss learned to parry QA's attacks, "
    "the day-one patch needs its own patch, and both have retained lawyers."
)

MAX_CHARS = 200


def main() -> None:
    if len(EXCUSE) > MAX_CHARS:
        raise SystemExit(f"excuse too long: {len(EXCUSE)} > {MAX_CHARS}")
    if "\n" in EXCUSE:
        raise SystemExit("excuse must stay on one line")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
