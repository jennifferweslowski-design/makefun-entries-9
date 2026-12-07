"""The Hundred-Play Pitch Jam: exactly four lines, under 120 words."""

import os

PITCH_LINES = [
    "Name: Graveyard Shift Bakery",
    "Hook: You bake bread for ghosts who pay in memories, and every loaf "
    "you sell changes what the town remembers tomorrow.",
    "Core loop: In 30 seconds you knead, proof and stamp one loaf, pick "
    "which ghost to serve, and watch their memory rewrite one street.",
    "Why replay: Every memory sold alters recipes, customers and the map, "
    "so no two nights ever bake the same town.",
]


def main() -> None:
    text = "\n".join(PITCH_LINES)
    assert len(PITCH_LINES) == 4
    labels = ["Name:", "Hook:", "Core loop:", "Why replay:"]
    assert all(line.startswith(label) for line, label in zip(PITCH_LINES, labels))
    assert len(text.split()) <= 120, len(text.split())
    assert len(text) <= 800, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
