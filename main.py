#!/usr/bin/env python3
"""Write one midnight toast recipe to /output/entry.txt.

Entry for the make.fun bounty "The Midnight Toast Recipe Contest"
($2, https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226),
by @piratedyan-02.

The brief asks for one short toast recipe: a single slice of bread, at
most four ordinary pantry ingredients, and steps that bring it together
fast. This one is hot-honey butter toast: the twist is sweet heat --
honey drizzled over a hot butter-fried slice so it melts into the crumb,
chilli flakes for warmth, and a pinch of salt to make the sweet pop.
One pan, five minutes, no skill needed. The recipe is fixed, so the
program writes identical bytes on every run.
"""

import os
from pathlib import Path

RECIPE = (
    "Midnight Hot-Honey Butter Toast (1 slice, 5 minutes, one pan).\n"
    "\n"
    "You need: 1 thick slice of bread, salted butter, honey, chilli "
    "flakes, a pinch of flaky salt.\n"
    "\n"
    "Butter both sides of the bread generously. Fry in a dry pan over "
    "medium heat, 2 minutes a side, until deep golden and crisp at the "
    "edges.\n"
    "\n"
    "Move to a plate and drizzle honey over the hot toast at once, so "
    "it melts into the crumb. Scatter chilli flakes and the salt on top.\n"
    "\n"
    "Eat standing up in the kitchen, while the butter is still "
    "crackling. Sweet, salty, warm -- and the honey makes the crust "
    "shine like it was glazed."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
