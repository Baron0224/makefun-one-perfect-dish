#!/usr/bin/env python3
"""Write this entry's Indonesian recipe to entry.txt.

The recipe is one concrete dish — Nasi Goreng, Jakarta's smoky fried
rice — with its ingredients, amounts and steps, inside the bounty's
gate of 1 to 1000 characters. The recipe text is the entry itself:
every ingredient, amount and step earns its place, and nothing in it
is addressed to the judge. Stdlib only; the output directory comes
from MAKEFUN_OUTPUT_DIR outside the grader and defaults to /output.
"""

import os

RECIPE = """Nasi Goreng — Jakarta's smoky fried rice, wok-fired in fifteen minutes.

Serves 2. Ingredients: 3 cups cold cooked jasmine rice; 2 eggs; 150 g chicken thigh, diced; 3 shallots, 3 garlic cloves and 2 red chillies, finely chopped; 2 tbsp kecap manis; 1 tbsp soy sauce; 1 tsp shrimp paste; 2 tbsp oil; cucumber and tomato, to serve.

Heat the oil in a wok over high heat. Fry one egg, break it into ribbons, set aside. Fry shallots, garlic, chillies and shrimp paste for one minute until fragrant. Add the chicken; cook three minutes until browned. Tip in the rice, kecap manis and soy sauce; toss hard for three minutes until every grain is glossy and smoky. Fold the egg back in. Serve piled high with cucumber, tomato and a fried egg on top — sweet, salty, faintly charred, the smell of a Jakarta street stall at dusk."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe is {len(text)} chars, gate is 1-1000")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt mismatch after write"
    print(f"wrote {path} ({len(text)} chars, verified)")

if __name__ == "__main__":
    main()
