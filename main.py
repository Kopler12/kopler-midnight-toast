#!/usr/bin/env python3
"""Midnight Peanut-Banana Crunch Toast.

Entry for make.fun's The Midnight Toast Recipe Contest
(u-carbon-forge-the-midnight-toast-recipe-contest-561c0226).

One thick slice of white bread, four pantry staples, and one
sweet-heat twist: hot honey over peanut butter and banana.

Deterministic, no network. Writes the recipe text to /output/entry.txt.
"""

import os

RECIPE = (
    "Midnight Peanut-Banana Crunch Toast. Take one thick slice of white bread "
    "and butter it generously with salted butter. Pan-toast over medium heat "
    "until deep golden and crisp at the edges. While still hot, spread crunchy "
    "peanut butter thick so it melts into the warm crumb. Top with coins of one ripe "
    "banana, soft and sweet against the crunch, then drizzle hot honey over "
    "everything so it pools into the nooks. Eat at once, standing in "
    "the kitchen: sweet, salty, crunchy, warm — a midnight classic with a "
    "sweet-heat twist."
)


def validate(text: str) -> None:
    """Reject text that would fail the contest gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry must be 1-600 characters, got {len(text)}")
    text.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8


def main() -> None:
    validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
