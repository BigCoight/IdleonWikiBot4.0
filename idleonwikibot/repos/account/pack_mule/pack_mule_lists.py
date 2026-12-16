"""The Pack Mule Crafter lists, worked out from the anvil recipes.

The task counts the distinct items a player has crafted. Two lists order every recipe, one by the raw
materials it takes in all, the other by the Smithing level it needs; a list stops at the task's last
threshold, and a recipe's ingredients that are recipes are crafted before it and count as items. Three
more are chosen by search (`pack_mule_search`) from the recipes of the anvil's first tabs, without the hard
items, to need the fewest different materials. Neither the game nor the server holds these lists.
"""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.models.world_1.anvil.recipe import Recipe
from idleonwikibot.repos.account.pack_mule import pack_mule_search as search

#: The lists that order every recipe.
FEWEST, LOWEST = "Fewest Materials", "Lowest Level First"

#: The lists chosen by search: each one's name and the last anvil tab (from 1) it may craft from.
TAB_LISTS: tuple[tuple[str, int], ...] = (("Up to Tab 2", 2), ("Up to Tab 3", 3), ("Up to Tab 4", 4))


class Crafting:
    """The anvil's recipes by the item each makes, as the lists read them."""

    def __init__(self, recipes: Mapping[str, Recipe]) -> None:
        #: Each recipe's craft level; a recipe with none (past its tab's level list) cannot be crafted.
        self.levels = {key: level for key, one in recipes.items() if (level := one.level_req_to_craft) is not None}
        self.recipes = {key: one for key, one in recipes.items() if key in self.levels}

    def name(self, key: str) -> str:
        return str(self.recipes[key].display_name or key)

    def level(self, key: str) -> int:
        return self.levels[key]

    def cost(self, key: str) -> int:
        """The raw materials a recipe takes in all, its intermediate crafts expanded."""
        one = self.recipes[key]
        parts = one.detailed_recipe.totals if one.detailed_recipe else one.components
        return sum(int(part.quantity) for part in parts)

    def made(self, key: str) -> list[str]:
        """The recipes ``key`` takes as ingredients, deepest first."""
        out: list[str] = []
        for part in self.recipes[key].components:
            if part.item in self.recipes and part.item != key:
                out += [one for one in [*self.made(part.item), part.item] if one not in out]
        return out

    def by_fewest(self, key: str) -> tuple[int, int, str]:
        return self.cost(key), self.level(key), self.name(key)

    def by_lowest(self, key: str) -> tuple[int, int, str]:
        return self.level(key), self.cost(key), self.name(key)

    def crafted(self, ranked: list[str], last: int | None = None) -> list[str]:
        """``ranked`` with each recipe after the recipes it takes, to ``last`` items where it is given."""
        out: list[str] = []
        for key in ranked:
            if last is not None and len(out) >= last:
                break
            out += [one for one in [*self.made(key), key] if one not in out]
        return out if last is None else out[:last]

    def lists(self, hard: frozenset[str], last: int) -> tuple[dict[str, list[str]], list[str]]:
        """Each list's recipes in the order to craft them, to ``last`` items; and a problem for each tab list
        the recipes cannot fill."""
        out = {FEWEST: self.crafted(sorted(self.recipes, key=self.by_fewest), last),
               LOWEST: self.crafted(sorted(self.recipes, key=self.by_lowest), last)}
        problems: list[str] = []
        searchable = {key: search.Recipe(int(one.tab), self.level(key), tuple((part.item, int(part.quantity)) for part in one.components))
                      for key, one in self.recipes.items()}
        for title, max_tab in TAB_LISTS:
            found = search.choose(searchable, max_tab, hard, last) if last else None
            if found is None:
                problems.append(f"fewer than {last} items can be crafted on tabs up to {max_tab}")
                continue
            out[title] = self.crafted(sorted(found.recipes, key=self.by_lowest), last)
        return out, problems

    def totals(self, crafted: list[str]) -> dict[str, int]:
        """The raw materials a whole list takes, summed over its crafts.

        A recipe is crafted as many times as its parents ask for it, and at least once, to count it; an
        ingredient that is not a recipe is a raw material. The list is deepest first, so walking it backwards
        meets every recipe before the recipes it takes.
        """
        demand: dict[str, int] = {}
        raw: dict[str, int] = {}
        for key in reversed(crafted):
            crafts = max(1, demand.get(key, 0))
            for part in self.recipes[key].components:
                held = demand if part.item in self.recipes else raw
                held[part.item] = held.get(part.item, 0) + crafts * int(part.quantity)
        return raw
