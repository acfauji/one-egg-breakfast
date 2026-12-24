"""One Egg, One Seriously Upgraded Breakfast.

The entry: one plain-text line (<=180 chars) naming a single smart egg
technique. Writes it to /output/entry.txt and checks the length first.
"""

from pathlib import Path

# The technique: frozen butter grated over the egg steams into flaky layers.
LINE = (
    "Grate frozen butter over a barely-set egg, lid on - the cold butter "
    "steams into layers: a croissant that clucked."
)

OUT = Path("/output/entry.txt")
MAX_CHARS = 180


def main() -> None:
    # Collapse whitespace so the written line is exactly one line.
    text = " ".join(LINE.split())
    assert len(text) <= MAX_CHARS, f"line is {len(text)} chars, over {MAX_CHARS}"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
