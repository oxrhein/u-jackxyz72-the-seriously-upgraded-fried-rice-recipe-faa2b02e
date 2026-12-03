"""The Seriously Upgraded Fried Rice Recipe entry.

Writes one complete fried rice recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The recipe is written for a beginner and stays inside the 1000
character gate: exact sauce, protein, vegetable and aromatic amounts,
step-by-step cooking with times and heat levels, two variation ideas,
and three tips for grains that stay separate, smoky and never soggy.
The full recipe is 761 characters — inside the 1000-character gate.
"""

import os

ENTRY = (
    "Seriously Upgraded Fried Rice, serves 2. Sauce: 2 tbsp soy sauce, "
    "1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, pinch white "
    "pepper. Protein: 2 eggs, 150g chicken thigh, diced. Veg: 100g frozen "
    "peas and carrots, 3 spring onions. Aromatics: 3 garlic cloves, 1 tbsp "
    "ginger. 1. Whisk the sauce; set aside. 2. Scramble eggs on high heat, "
    "1 min; remove. 3. Sear chicken 3 min on high; add garlic and ginger, "
    "30 sec. 4. Add 3 cups day-old rice; fry 3 min, pressing flat. 5. Pour "
    "sauce around the edges; toss 2 min on high. 6. Fold in eggs, peas, "
    "carrots and spring onions; 1 min more. Variations: swap chicken for "
    "prawns and add chilli; or go vegetarian with smoked tofu and extra "
    "egg. Tips: use day-old rice; wok smoking hot before the oil; never "
    "crowd the pan."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
