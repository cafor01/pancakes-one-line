"""make.fun entry for 'One-Line Recipe for the Perfect Pancakes'."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Stir 1 cup flour, 2 tsp baking powder, 1 tbsp sugar, 1/4 tsp salt, "
    "3/4 cup milk, 1 egg, and 2 tbsp melted butter, keeping it lumpy; "
    "rest 10 min, cook on medium, flip as bubbles pop, and brown 1 min."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 200, f"Unexpected length: {len(ENTRY_TEXT)}"
    assert all(32 <= ord(ch) <= 126 for ch in ENTRY_TEXT), "Entry must be printable ASCII"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
