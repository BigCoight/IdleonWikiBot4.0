"""Pair the live Unlocking Recipes table (an HTML <table>) with the recipes the game's rule gives.

    python .claude/scratch/w13_recipes_compare.py SECTIONS

Reads the live Cooking page and Data:Breeding Notes; writes nothing. For each
live row prints the three combinations beside the computed ones where they
differ, and counts rows that agree.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.models.types import GameText  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402
from idleonwikibot.repos.world4.cooking_meal_repo import CookingMealRepo  # noqa: E402
from idleonwikibot.repos.world4.cooking_recipe_repo import CookingRecipeRepo  # noqa: E402
from idleonwikibot.repos.world4.cooking_spice_repo import CookingSpiceRepo  # noqa: E402

ROW = re.compile(r"<tr><td>\{\{Icons\|([^|}]*)\|text=[^}]*\}\}</td>(.*?)</tr>", re.S)
CELL = re.compile(r"<td>(.*?)</td>", re.S)


def said(text: object) -> str:
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def main() -> None:
    source = Source.for_version(Version("1.22", Path(sys.argv[1])))
    w = Wiki(DEFAULT_API)
    page = w.read("Cooking") or ""
    notes = w.read("Data:Breeding Notes") or ""
    territory = dict(re.findall(r"\{\{TableNote\|territories\|([^|]*)\|territory=([^}|]*)\}\}", notes))
    spices = {one.index: territory.get(said(one.fight), f"#{one.index}")
              for one in source.repo(CookingSpiceRepo).as_list}
    meals = {said(one.name): at for at, one in enumerate(source.repo(CookingMealRepo).as_list)}
    recipes = {one.meal: one for one in source.repo(CookingRecipeRepo).as_list}
    rows = ROW.findall(page)
    print(f"live rows: {len(rows)}; computed meals: {len(recipes)}")
    same = 0
    for name, cells in rows:
        at = meals.get(name)
        recipe = recipes.get(at) if at is not None else None
        parts = CELL.findall(cells)
        live = []
        for group in range(3):
            fire, luck, combo = parts[3 * group:3 * group + 3] if len(parts) >= 3 * group + 3 else ("", "", "")
            live.append((re.sub(r"\{\{Numdisplay\|([^}]*)\}\}", r"\1", fire).strip(), luck.strip(),
                         tuple(re.findall(r"\{\{Spice\|([^}]*)\}\}", combo))))
        mine = []
        for combo in (recipe.best_luck, recipe.best_fire, recipe.earliest) if recipe else (None,) * 3:
            mine.append((f"{combo.fire:g}", f"{100 * combo.chance:.3g}%",
                         tuple(spices[s] for s in combo.spices)) if combo else ("", "", ()))
        agree = [a[2] == b[2] for a, b in zip(live, mine, strict=True)]
        if all(agree):
            same += 1
            continue
        print(f"== {name} (meal {at})")
        for label, a, b, ok in zip(("luck", "fire", "earliest"), live, mine, agree, strict=True):
            if not ok:
                print(f"   {label:8} live {a}\n   {'':8} game {b}")
    print(f"{same} of {len(rows)} rows agree in all three combinations")
    missing = sorted(set(recipes) - {meals.get(name) for name, _ in rows})
    print("meals the game can unlock and the live table lacks:", missing)


if __name__ == "__main__":
    main()
