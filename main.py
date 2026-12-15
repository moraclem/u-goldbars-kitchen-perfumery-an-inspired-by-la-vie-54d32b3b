#!/usr/bin/env python3
"""Write one short DIY perfume recipe inspired by La Vie Est Belle.

The blend is an original kitchen recipe built only from the fragrance's
public notes (blackcurrant, pear, iris, jasmine, orange blossom, praline,
vanilla, patchouli, tonka bean). It is not the proprietary formula.
Pure standard library; writes the recipe text to /output/entry.txt.
"""

import os

# Fragrance oils in grams, grouped top / heart / base.
TOP = [("blackcurrant oil", 0.3), ("pear oil", 0.3)]
HEART = [("iris oil", 0.4), ("jasmine oil", 0.4), ("orange blossom oil", 0.4)]
BASE = [
    ("praline accord", 0.8),
    ("vanilla oil", 0.7),
    ("tonka bean oil", 0.5),
    ("patchouli oil", 0.2),
]
CARRIER = ("perfumer's alcohol", 16.0)

NOTES = [
    "blackcurrant",
    "pear",
    "iris",
    "jasmine",
    "orange blossom",
    "praline",
    "vanilla",
    "patchouli",
    "tonka bean",
]


def group_line(label, items):
    parts = ", ".join(f"{name} {grams:.1f} g" for name, grams in items)
    return f"{label}: {parts}."


def build_recipe():
    oil_total = sum(g for _, g in TOP + HEART + BASE)
    batch_total = oil_total + CARRIER[1]
    lines = [
        "La Vie Est Belle-inspired kitchen perfume: an original blend "
        "from its public notes, not the proprietary formula.",
        group_line("Top", TOP),
        group_line("Heart", HEART),
        group_line("Base", BASE),
        f"Carrier: {CARRIER[0]} {CARRIER[1]:.1f} g "
        f"(total {batch_total:.1f} g = {oil_total:.1f} g oils + "
        f"{CARRIER[1]:.1f} g alcohol).",
        "Method: put a clean glass bottle on a kitchen scale, zero it, "
        "add base oils, then heart, then top, checking each weight. "
        "Add the alcohol, cap, and swirl one minute. Rest dark and cool "
        "for 14 days, shaking gently daily the first week, then filter "
        "through a coffee filter into a spray bottle.",
        "Patch test: dab some on your inner wrist, wait 24 hours, "
        "stop if irritation appears.",
    ]
    return "\n".join(lines)


def self_check(text):
    assert 1 <= len(text) <= 800, f"length {len(text)} outside 1-800"
    assert text.strip(), "recipe is only whitespace"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    last_line = text.strip().splitlines()[-1].lower()
    assert last_line.startswith("patch test"), "patch test must end the text"
    oil_total = sum(g for _, g in TOP + HEART + BASE)
    assert abs(oil_total + CARRIER[1] - 20.0) < 1e-9, "grams must total 20.0"


def main():
    recipe = build_recipe()
    self_check(recipe)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(recipe)


if __name__ == "__main__":
    main()
