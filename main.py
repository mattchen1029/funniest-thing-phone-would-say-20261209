"""The funniest thing your phone would say.

Writes one line, in the phone's own voice, to /output/entry.txt.
The gate requires UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os

LINE = "You stare at me 7 hours a day and still call me the distraction."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Verify the written file round-trips exactly as the gate will read it.
    with open(out_path, encoding="utf-8") as f:
        assert f.read().strip() == text


if __name__ == "__main__":
    main()
