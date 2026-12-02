#!/usr/bin/env python3
"""make.fun bounty entry: One Pound, One Perfect Banana Cake.

Writes one classic banana cake recipe built on one pound each of
flour, butter, sugar, eggs and very ripe bananas to /output/entry.txt.
Deterministic: the same text on every run.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE
1 lb (454 g) plain flour, 1 lb (454 g) soft butter, 1 lb (454 g) caster sugar, 1 lb (454 g) eggs (about 8), 1 lb (454 g) very ripe bananas, mashed (about 4). 1 tsp baking powder, 1 tsp bicarbonate of soda, a pinch of salt, 2 tsp vanilla.
1. Heat oven to 180°C (160°C fan); butter and line a 23 cm round tin.
2. Beat butter and sugar 4 min until pale and fluffy.
3. Beat in eggs one at a time, then vanilla and mashed banana.
4. Fold in flour, baking powder, soda and salt until just combined.
5. Bake 55-60 min until a skewer comes out clean and the top springs back.
6. Cool 10 min in the tin, then turn out onto a rack.
Variations: fold in 100 g dark chocolate chips and 1 tsp cinnamon; or swap half the sugar for brown sugar and top with banana slices and honey.
Tips: use black-spotted bananas, their sugars keep the crumb moist; cream butter and sugar fully or the cake rises unevenly; mash, never blend, bananas, so the flavour stays bold."""

def build_recipe():
    return RECIPE


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(build_recipe())


def main():
    write_entry()


if __name__ == "__main__":
    main()
