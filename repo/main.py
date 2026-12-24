"""One Egg, One Seriously Upgraded Breakfast.

Writes one plain-text line (<=180 chars) to /output/entry.txt: the smart
egg upgrade the judge reads. Validates length before writing.
"""

from pathlib import Path

LINE = (
    "Grate frozen butter over the egg before steaming - it steams into "
    "layers, like a croissant that clucked."
)

OUT = Path("/output/entry.txt")
MAX_CHARS = 180


def main() -> None:
    text = " ".join(LINE.split())
    assert len(text) <= MAX_CHARS, f"line is {len(text)} chars, over {MAX_CHARS}"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
