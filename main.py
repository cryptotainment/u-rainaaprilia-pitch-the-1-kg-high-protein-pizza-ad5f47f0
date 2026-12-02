#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for a 1 kg high-protein pizza to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    "One kilo of pizza, 150 grams of protein, and it still tastes like "
    "pizza. The dough is 200 g flour kneaded with 200 g Greek yogurt and "
    "two eggs; on top go 300 g seasoned chicken breast, 150 g low-fat "
    "mozzarella and a spoonful of tomato sauce. That is about 150 g of "
    "protein in one whole kilo \u2014 chicken, yogurt, cheese and egg doing "
    "the heavy lifting. Bake it 25 minutes at 220\u00b0C in a home oven "
    "until the crust blisters and the cheese bubbles. Crisp base, stretchy "
    "cheese, real toppings: a cheat meal that hits your macros. Bake it "
    "tonight."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of gate range"
    assert text.strip(), "entry must not be whitespace only"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
