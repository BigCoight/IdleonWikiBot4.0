"""``Module:PackMule/data.json``: the anvil recipes to craft, in order, for the Pack Mule Crafter task.

The task counts the distinct items a player has crafted, and each of its levels needs a
threshold of them (``TaskRepo``). Two lists of recipes are worked out from the anvil recipes
(``AnvilRecipeRepo``): one orders them by the raw materials each takes in all, the other by the
Smithing level each needs. A list stops when the count of distinct items crafted reaches the
last threshold; a recipe's ingredients that are recipes themselves are crafted before it, and
count as items. Three more lists are chosen from the recipes of the anvil's first tabs, without the
hard items the wiki lists by hand (``pack_mule_hard``), to need the fewest different materials and,
among those, the smallest quantity of any one (``pack_mule_search``). Neither the game nor the
server holds these lists: they are worked out here, and the wiki says so.
"""

from __future__ import annotations

import functools
from collections.abc import Callable
from typing import Any, ClassVar

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.world_1.anvil.recipe import Recipe
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.tasks.task_repo import TaskRepo
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.subjects.account.pack_mule import pack_mule_hard, pack_mule_search

#: The task, by the name the game gives it.
TASK = "Pack Mule Crafter"

#: Each list's name, and the order its recipes are taken in: from the recipe's name,
#: the recipe, and the raw materials it takes in all.
type Order = Callable[[str, Recipe, int], tuple[Any, ...]]
LISTS: tuple[tuple[str, Order], ...] = (
    ("Fewest Materials", lambda name, one, cost: (cost, one.level_req_to_craft, name)),
    ("Lowest Level First", lambda name, one, cost: (one.level_req_to_craft, cost, name)),
)

#: The lists chosen by search: each one's name and the last anvil tab (from 1) it may craft from, and
#: the field its smithing level has in the levels table.
TAB_LISTS: tuple[tuple[str, int, str], ...] = (
    ("Up to Tab 2", 2, "tab2"),
    ("Up to Tab 3", 3, "tab3"),
    ("Up to Tab 4", 4, "tab4"),
)
#: The levels table's field for each ordered list's smithing level.
LEVEL_FIELDS = {"Fewest Materials": "fewest", "Lowest Level First": "lowest"}

#: A material of a recipe: its quantity before its picture and a link to its page. An item display
#: carries a hover card that costs about 4.6 KB of the wiki's 2 MB include cap, and a list holds
#: about 330 ingredients: the items to craft and the materials needed are item displays.
MATERIAL = col.amount(
    field="quantity", after="x&#32;",
    then=[col.picture(file="{item}.png", size=24, name="item", name_link=True, id="ingredient")],
)


class PackMule(Subject):
    """The recipes to craft for each level of the Pack Mule Crafter task, and the materials they take, by ``list``."""

    place = Place("Pack Mule")

    levels = Table(
        "level_rows", key="level", caption="Levels", form="table",
        columns=[
            col.amount("Level", "level"),
            col.amount("Items", "items"),
            col.amount("Smithing Level, Fewest Materials", "fewest"),
            col.amount("Smithing Level, Lowest Level First", "lowest"),
            col.amount("Smithing Level, Up to Tab 2", "tab2", empty="&mdash;"),
            col.amount("Smithing Level, Up to Tab 3", "tab3", empty="&mdash;"),
            col.amount("Smithing Level, Up to Tab 4", "tab4", empty="&mdash;"),
        ],
    )
    crafts = Table(
        "craft_rows", key="item", filters=("list",), caption="{list}", form="upgrade",
        columns=[
            col.item("Item", "item"),
            col.amount("#", "order"),
            col.amount("Smithing Level", "smithing"),
            col.amount("Task Level", "reaches", empty=""),
            col.list_of("Materials", "materials", MATERIAL, sep="<br>"),
        ],
    )
    materials = Table(
        "material_rows", key="item", filters=("list",), caption="{list}", form="upgrade",
        columns=[
            col.item("Material", "item"),
            col.amount("Quantity", "quantity", before="x"),
        ],
    )

    # -- what the recipes hold ------------------------------------------------

    @functools.cached_property
    def _recipes(self) -> dict[str, Recipe]:
        return dict(self.source.repo(AnvilRecipeRepo).items())

    @functools.cached_property
    def _thresholds(self) -> list[int]:
        task = self.source.repo(TaskRepo).get(TASK)
        if task is None:
            self.source.version.problem(f"Pack Mule Crafter: the game has no task {TASK!r}")
            return []
        return [int(one) for one in task.thresholds if one is not None]

    def _name(self, key: str) -> str:
        return str(self._recipes[key].display_name or key)

    def _cost(self, key: str) -> int:
        """The raw materials a recipe takes in all, its intermediate crafts expanded."""
        one = self._recipes[key]
        parts = one.detailed_recipe.totals if one.detailed_recipe else one.components
        return sum(int(part.quantity) for part in parts)

    def _made(self, key: str) -> list[str]:
        """The recipes ``key`` takes as ingredients, deepest first."""
        out: list[str] = []
        for part in self._recipes[key].components:
            if part.item in self._recipes and part.item != key:
                out += [one for one in [*self._made(part.item), part.item] if one not in out]
        return out

    #: The hard items' names, where a test sets them; otherwise the wiki's list is read.
    hard_names: ClassVar[frozenset[str] | None] = None

    @functools.cached_property
    def _hard(self) -> frozenset[str]:
        """The internal names of the hard items: recipes and the materials they and other recipes take."""
        names = type(self).hard_names
        if names is None:
            names, problem = pack_mule_hard.read(Wiki(DEFAULT_API).read)
            if problem:
                self.source.version.problem(f"Pack Mule: {problem}")
        items = set(self._recipes) | {part.item for one in self._recipes.values() for part in one.components}
        return frozenset(item for item in items if self.source.item_name(item) in names)

    def _in_order(self, chosen: frozenset[str]) -> list[str]:
        """``chosen`` in the order to craft it: by Smithing level, each recipe after the recipes it takes."""
        out: list[str] = []
        ranked = sorted(chosen, key=lambda k: (self._recipes[k].level_req_to_craft, self._cost(k), self._name(k)))
        for key in ranked:
            out += [one for one in [*self._made(key), key] if one not in out]
        return out

    @functools.cached_property
    def _lists(self) -> dict[str, list[str]]:
        """Each list's recipes in the order to craft them, to the last threshold."""
        last = self._thresholds[-1] if self._thresholds else 0
        out: dict[str, list[str]] = {}
        for title, order in LISTS:
            crafted: list[str] = []
            ranked = sorted(self._recipes, key=lambda k: order(self._name(k), self._recipes[k], self._cost(k)))
            for key in ranked:
                if len(crafted) >= last:
                    break
                crafted += [one for one in [*self._made(key), key] if one not in crafted]
            out[title] = crafted[:last]
        searchable = {
            key: pack_mule_search.Recipe(
                one.tab, one.level_req_to_craft, tuple((part.item, int(part.quantity)) for part in one.components)
            )
            for key, one in self._recipes.items()
        }
        for title, max_tab, _field in TAB_LISTS:
            found = pack_mule_search.choose(searchable, max_tab, self._hard, last) if last else None
            if found is None:
                self.source.version.problem(f"Pack Mule: fewer than {last} items can be crafted on tabs up to {max_tab}")
                continue
            out[title] = self._in_order(found.recipes)[:last]
        return out

    def _smithing(self, crafted: list[str]) -> list[int]:
        """The Smithing level the recipes up to each item need."""
        level, out = 0, []
        for key in crafted:
            level = max(level, self._recipes[key].level_req_to_craft)
            out.append(level)
        return out

    def _totals(self, crafted: list[str]) -> dict[str, int]:
        """The raw materials a whole list takes, summed over its crafts.

        A recipe is crafted as many times as its parents ask for it, and at least once, to count it;
        an ingredient that is not a recipe is a raw material. The list is deepest first, so walking
        it backwards meets every recipe before the recipes it takes.
        """
        demand: dict[str, int] = {}
        raw: dict[str, int] = {}
        for key in reversed(crafted):
            crafts = max(1, demand.get(key, 0))
            for part in self._recipes[key].components:
                if part.item in self._recipes:
                    demand[part.item] = demand.get(part.item, 0) + crafts * int(part.quantity)
                else:
                    raw[part.item] = raw.get(part.item, 0) + crafts * int(part.quantity)
        return raw

    # -- the tables -----------------------------------------------------------

    def level_rows(self) -> list[dict[str, Any]]:
        needed = {title: self._smithing(crafted) for title, crafted in self._lists.items()}
        fields = {**LEVEL_FIELDS, **{title: field for title, _tab, field in TAB_LISTS}}
        return [
            {
                "level": at + 1,
                "items": count,
                **{field: needed[title][count - 1] for title, field in fields.items() if title in needed},
            }
            for at, count in enumerate(self._thresholds)
        ]

    def craft_rows(self) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        for title, crafted in self._lists.items():
            for order, key in enumerate(crafted, 1):
                reached = [at + 1 for at, count in enumerate(self._thresholds) if count == order]
                one = self._recipes[key]
                rows.append({
                    "list": title,
                    "order": order,
                    "item": self._name(key),
                    "smithing": one.level_req_to_craft,
                    "materials": [
                        {"item": self.source.item_name(part.item), "quantity": int(part.quantity)}
                        for part in one.components
                    ],
                    "reaches": reached[0] if reached else None,
                })
        return rows

    def material_rows(self) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        for title, crafted in self._lists.items():
            totals = self._totals(crafted)
            for item, quantity in sorted(totals.items(), key=lambda one: (-one[1], self.source.item_name(one[0]))):
                rows.append({"list": title, "item": self.source.item_name(item), "quantity": quantity})
        return rows
