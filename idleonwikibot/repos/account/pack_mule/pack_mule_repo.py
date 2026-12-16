"""The Pack Mule Crafter lists (`pack_mule_lists`): the hard items they are chosen without, each list's crafts,
the Smithing level each task level needs, and the raw materials each list takes."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.account.tasks.pack_mule_listing import (
    PackMuleCraft,
    PackMuleHard,
    PackMuleLevel,
    PackMuleMaterial,
    PackMulePart,
)
from idleonwikibot.models.overrides.tables.pack_mule_hard_items import (
    PackMuleHardItemsFile,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pack_mule.pack_mule_lists import (
    FEWEST,
    LOWEST,
    TAB_LISTS,
    Crafting,
)
from idleonwikibot.repos.account.tasks.task_repo import TaskRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo

#: The task, by the name the game gives it.
TASK = "Pack Mule Crafter"

#: The levels table's field for each list's Smithing level.
LEVEL_FIELDS: dict[str, str] = {FEWEST: "fewest", LOWEST: "lowest", **{title: f"tab{tab}" for title, tab in TAB_LISTS}}


def thresholds(tasks: TaskRepo) -> list[int]:
    """The distinct items each level of the task counts; none where the build has no such task."""
    task = tasks.get(TASK)
    if task is None:
        tasks.version.problem(f"Pack Mule Crafter: the game has no task {TASK}")
        return []
    return [int(one) for one in task.thresholds if one is not None]


class PackMuleHardRepo(Repository[PackMuleHard]):
    """The hard items of ``overrides/tables/pack_mule_hard_items``, by item: each must be an item of the build."""

    place = Place("Pack Mule")

    known_items: ItemRepo

    def build(self) -> None:
        for one in override_file(PackMuleHardItemsFile).item:
            if self.known_items.get(one.item) is None:
                self.version.problem(f"pack_mule_hard_items: {one.item} ({one.name}) is not an item of the build")
            self.add(one.item, PackMuleHard.from_record(one))


class PackMuleCraftRepo(Repository[PackMuleCraft]):
    """Each list's crafts in order, keyed ``list|order``."""

    place = Place("Pack Mule")

    recipes: AnvilRecipeRepo
    tasks: TaskRepo
    hard: PackMuleHardRepo

    def build(self) -> None:
        counts = thresholds(self.tasks)
        crafting = Crafting(dict(self.recipes.items()))
        lists, problems = crafting.lists(frozenset(self.hard.by_key), counts[-1] if counts else 0)
        for problem in problems:
            self.version.problem(f"Pack Mule: {problem}")
        for title, crafted in lists.items():
            for order, key in enumerate(crafted, 1):
                one = crafting.recipes[key]
                reached = next((at + 1 for at, count in enumerate(counts) if count == order), None)
                self.add(f"{title}|{order}", PackMuleCraft(
                    list=title, order=order, item=ItemId(key), smithing=one.level_req_to_craft,
                    materials=PackMulePart.from_records(one.components), reaches=reached))


class PackMuleLevelRepo(Repository[PackMuleLevel]):
    """Each level of the task: the items it counts and the Smithing level each list needs to reach it."""

    place = Place("Pack Mule")

    crafts: PackMuleCraftRepo
    tasks: TaskRepo

    def build(self) -> None:
        needed: dict[str, list[int]] = {}
        for one in self.crafts.as_list:
            held = needed.setdefault(one.list, [])
            held.append(max([*held[-1:], int(one.smithing)]))
        for at, count in enumerate(thresholds(self.tasks)):
            levels: dict[str, int] = {}
            for title, held in needed.items():
                if count <= len(held):
                    levels[LEVEL_FIELDS[title]] = held[count - 1]
            self.add(str(at + 1), PackMuleLevel(level=at + 1, items=count, **levels))


class PackMuleMaterialRepo(Repository[PackMuleMaterial]):
    """The raw materials each list takes, the most first, keyed ``list|item``."""

    place = Place("Pack Mule")

    crafts: PackMuleCraftRepo
    recipes: AnvilRecipeRepo
    known_items: ItemRepo

    def build(self) -> None:
        crafting = Crafting(dict(self.recipes.items()))
        lists: dict[str, list[str]] = {}
        for one in self.crafts.as_list:
            lists.setdefault(one.list, []).append(str(one.item))
        for title, crafted in lists.items():
            totals = crafting.totals(crafted)
            for item in sorted(totals, key=_most_first(totals, self._name)):
                self.add(f"{title}|{item}", PackMuleMaterial(list=title, item=ItemId(item), quantity=totals[item]))

    def _name(self, key: str) -> str:
        found = self.known_items.get(key)
        return key if found is None else found.render()


def _most_first(totals: dict[str, int], name: Callable[[str], str]) -> Callable[[str], tuple[int, str]]:
    """A sort key: the larger total first, then by name."""

    def key(item: str) -> tuple[int, str]:
        return -totals[item], name(item)

    return key
