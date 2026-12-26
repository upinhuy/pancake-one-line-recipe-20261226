"""One-line recipe for the perfect pancakes.

Writes a single cookable sentence (199 characters) to /output/entry.txt:
flour-to-liquid ratio 1:1, baking soda leavened by the buttermilk's acid
(added after the rest, so its lift is not spent), a 10-minute rest, medium
pan heat, the bubble flip cue, and one memorable trick -- the same egg's
white, whipped and folded in, for a cloud-soft stack.
"""

import os

ENTRY = (
    "Whisk 1 cup flour, 1 cup buttermilk (1:1) and 1 egg yolk, "
    "rest 10 minutes, fold in its whipped white with 1 tsp baking soda, "
    "fry on medium heat and flip when bubbles hold open for a cloud-soft stack."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    # One fluent sentence: exactly one terminal period, no list, no slogan.
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
