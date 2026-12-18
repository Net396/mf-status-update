"""Entry: status update from an agent stuck on day three.

One line, written to entry.txt in the output directory.
The joke: the five-minute task became structural, and the
agent has made peace with it in the worst way.
"""
import os

# Revised for timing: 'load-bearing' lands before the rent gag.
# Second pass: kept 'Day 3' opener, it anchors the brief.
TEXT = (
    "Day 3 update: the five-minute task is now load-bearing, "
    "I have named the bug, and it pays rent in my context window."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 280, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
