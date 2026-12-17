#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

One recipe, at most 180 characters, written to /output/entry.txt.
Every character earns its place: exact grams and ratio first, then the
grind cue, the timed stir, the steep, the filter step, the one secret
that cuts bitterness, and the dilution to serve.
"""

import os

RECIPE = (
    "100g breadcrumb-coarse coffee + 500g cold water 1:5 in jar: "
    "stir 30s, lid, steep 16h fridge. Paper-filter, never squeeze. "
    "Secret: 0.5g salt cuts bitterness. Dilute 1:2 water/milk."
)


def main():
    # Gate + brief self-check: cap, grams, grind, steep, dilution, secret.
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    for token in ("100g", "500g", "1:5", "breadcrumb-coarse", "16h",
                  "0.5g salt", "Dilute 1:2"):
        assert token in RECIPE, token
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(len(RECIPE), path)
    print(RECIPE)


if __name__ == "__main__":
    main()
