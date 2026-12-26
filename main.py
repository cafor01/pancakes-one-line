"""make.fun entry for 'One-Line Recipe for the Perfect Pancakes'."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Whip 1 egg white stiff to fold into 1 cup flour, 2 tsp baking powder, "
    "1 tbsp sugar, 1/4 tsp salt, 3/4 cup milk, 1 yolk, and 2 tbsp melted butter "
    "rested 10 min; cook medium-low, flip as bubbles pop."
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
