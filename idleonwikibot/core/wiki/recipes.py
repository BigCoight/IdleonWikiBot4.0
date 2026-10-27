"""The anvil, one page per tab.

Each tab lists its slots in the order the anvil shows them, and a slot names its
ingredients in pairs -- the thing and how many -- on one line each, which is
what the template reads.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.world_1.anvil.recipe import Recipe
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo

#: How many ingredients a slot's template has room for.
SLOTS = 4


def _ingredients(recipe: Recipe, source: Source) -> str:
    """The ingredient pairs, one line each, numbered as the template wants."""
    lines = ""
    for index, part in enumerate(recipe.components[:SLOTS], start=1):
        lines += (
            f"|resource{index}={source.item_name(part.item)}"
            f"|quantity{index}={part.quantity}\n"
        )
    return lines


def _slot(recipe: Recipe, tab: str, source: Source) -> str:
    body = template.parameters(
        [
            ("name", recipe.display_name or recipe.internal_name),
            ("anvtab", tab),
            ("craftnum", recipe.craft_number),
            ("levelreq", recipe.level_req_to_craft),
            ("expgiven", recipe.exp_given),
            ("recipefrom", ""),
        ]
    )
    return "{{ForgeSlot\n" + body + _ingredients(recipe, source) + "}}\n"


def pages(source: Source) -> list[tuple[str, str]]:
    """Every anvil tab's page, by the tab's own name."""
    by_tab: dict[int, list[Recipe]] = {}
    for recipe in source.repo(AnvilRecipeRepo).as_list:
        by_tab.setdefault(int(recipe.tab), []).append(recipe)

    written = []
    for tab, recipes in sorted(by_tab.items()):
        name = f"Anvil Tab {tab}"
        head = template.inline("Smithing/head", tab) + "\n"
        written.append((name, head + "".join(_slot(one, name, source) for one in recipes)))
    return written
