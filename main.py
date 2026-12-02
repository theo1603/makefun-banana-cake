"""One Pound, One Perfect Banana Cake - make.fun entry.

Writes one complete classic banana cake recipe, built on one pound each
of flour, butter, sugar, eggs and very ripe bananas, to /output/entry.txt.

Python 3.13, stdlib only, no network, fully deterministic: the recipe text
is a constant, so every run writes byte-identical output.
"""

import os
from pathlib import Path

RECIPE = """ONE-POUND BANANA CAKE

1 lb (454 g) each: self-raising flour, butter, sugar, eggs (about 9 large), very ripe bananas; plus 1 tsp vanilla, 1 tsp baking powder, a pinch of salt.

Heat oven to 180C (350F). Grease and line two 900 g loaf tins. Beat butter and sugar 4 min until pale and fluffy. Beat in eggs one at a time. Mash bananas with vanilla; stir in. Fold in flour, baking powder and salt until just combined.

Divide between tins; bake 55-65 min, until a skewer comes out clean and the top springs back. Cool 10 min in tins, then turn out. Slice thick while warm: tender golden crumb, buttery edges, banana in every mouthful.

VARIATIONS
Chocolate: swap 60 g flour for cocoa; add dark-chocolate chunks.
Walnut spice: 80 g walnuts, 1 tsp cinnamon, a pinch of nutmeg.

TIPS
Moist crumb: weigh peeled bananas; a full pound keeps it tender.
Even rise: cream butter and sugar until pale; cold butter traps no air, so it stays flat.
Banana flavour: use near-black bananas; yellow ones taste bland.
"""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
