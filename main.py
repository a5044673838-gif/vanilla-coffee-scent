"""Vanilla-coffee room scent recipe entry.

Writes the entry text to /output/entry.txt.
Character count: 780 characters including the final newline;
the competition limit is 800 characters.
"""

import os

ENTRY = """Vanilla Coffee Room Scent - Stovetop Simmer

You need: 500 ml water, 3 tablespoons coarsely ground coffee, 1 vanilla pod split lengthwise (seeds scraped in), 1 cinnamon stick, 2 teaspoons brown sugar, 1 strip orange peel (5 cm, no white pith), and a pinch of salt.

1. Put everything in a small saucepan and bring just to a boil.
2. Lower to the gentlest simmer for 20 minutes, topping up with hot water so it never boils dry. Never leave it unattended.
3. Strain into a heatproof bowl and set it in the room, or keep simmering on low for up to 2 hours.

The scent is warm cafe luxury: dark roasted coffee softened by creamy vanilla, brown sugar rounding the edges, a whisper of cinnamon and orange lifting it clear of bitterness. Room scent only - do not apply to skin or drink.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
