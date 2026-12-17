#!/usr/bin/env python3
"""Luxury vanilla-coffee room scent, simmered from kitchen staples.

The program prints one short recipe to MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to "." locally). Room scent only: nothing here is drunk,
worn on skin, or flammable.
"""

import os

HEADLINE = "Luxury Vanilla Coffee Simmer Pot"

# (amount, item) -- every quantity exact, every item an ordinary kitchen staple.
PANTRY = (
    ("2 cups", "water"),
    ("1 tbsp", "coarsely ground coffee"),
    ("1 tsp", "vanilla extract"),
    ("1 wide strip", "orange peel, about 2 inches"),
)

DIRECTIONS = (
    "Pour the water into a small pan; stir in the coffee, vanilla and peel.",
    "Warm on low heat until it just simmers; never let it boil.",
    "Simmer gently 15 minutes, stirring once halfway; top up with a splash of water if it drops low.",
    "Take off the heat and leave the pot in the room; re-warm 10 minutes when the scent fades.",
)

AROMA = (
    "Warm, creamy vanilla folded through slow-roasted coffee, lifted by "
    "a bright thread of orange -- a cafe at golden hour, soft and unhurried. "
    "Vanilla leads, coffee follows; neither note shouts."
)

CAUTION = "Room scent only. Never drink it, never put it on skin."


def render_recipe():
    pantry_lines = [f"{amount} {item}" for amount, item in PANTRY]
    method_lines = [
        f"{index}. {direction}"
        for index, direction in enumerate(DIRECTIONS, start=1)
    ]
    blocks = [
        HEADLINE,
        "You need\n" + "\n".join(pantry_lines),
        "Method\n" + "\n".join(method_lines),
        "Scent\n" + AROMA,
        CAUTION,
    ]
    return "\n\n".join(blocks) + "\n"


def main():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(destination, exist_ok=True)
    recipe = render_recipe()
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(recipe)


if __name__ == "__main__":
    main()
