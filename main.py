"""Spam, Corn & Brown-Butter Miso Fried Rice.

Writes one complete fried rice recipe to /output/entry.txt (1-1000 chars).

The upgrade: the sauce is not soy. Butter is browned until it smells like
hazelnuts, white miso is whisked into it until it melts into caramel, and
sweetcorn is charred dry in the wok first. Spam crisps in the brown butter,
and a 90-second press gives the rice a smoky crisp bottom.
"""

import os
import stat

LINES = [
    "SPAM, CORN & BROWN-BUTTER MISO FRIED RICE",
    "Sauce: 1 tbsp white miso, 1 tsp soy, 1 tsp sugar, 1 tsp sesame oil, "
    "whisked smooth. 150g Spam, diced small; 100g sweetcorn; 2 eggs, beaten; "
    "3 garlic cloves, sliced; 3 spring onions, chopped; "
    "2 cups cold day-old rice.",
    "1. Dry wok, highest heat, 2 min. Corn in, no oil, 2 min till black "
    "spots. Tip out.",
    "2. 1 tbsp butter in, medium-high, 90 sec till it foams brown and smells "
    "like hazelnuts. Whisk in the miso - it melts into caramel. Spam in, "
    "2 min till the edges crisp.",
    "3. Garlic 30 sec, rice in, press flat, leave alone 90 sec - the bottom "
    "crisps and smoke rises.",
    "4. Sauce over, toss 1 min. Push aside, eggs in, scramble 40 sec, fold "
    "through. Corn and spring onions in, toss 30 sec. Serve.",
    "Vary: swap Spam for 150g prawns; or stir in 80g kimchi with an extra "
    "1 tsp sugar.",
    "Tips: cold rice only - warm rice steams soggy. Hottest wok, never crowd "
    "it. Don't stir the press - the 90-sec rest is what makes it smoky.",
]

RECIPE = "\n".join(LINES)


REQUIRED_BITS = (
    "miso",          # exact sauce
    "150g Spam",     # protein
    "sweetcorn",     # vegetables
    "2 eggs",        # egg
    "garlic",        # aromatics
    "highest heat",  # heat levels
    "90 sec",        # times
    "Vary:",         # two variation ideas follow
    "Tips:",         # three tips follow
)


def check_recipe(text):
    """Zero-defect pre-check: every required element must be present."""
    if not (1 <= len(text) <= 1000):
        raise ValueError("entry must be 1-1000 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    for bit in REQUIRED_BITS:
        if bit not in text:
            raise ValueError("missing required element: %r" % bit)


def main():
    check_recipe(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = RECIPE.encode("utf-8")
    assert 1 <= len(data) <= 1000, "entry must be 1-1000 characters"
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
