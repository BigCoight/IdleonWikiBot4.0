"""The Ore Munchers' foods."""

from __future__ import annotations

from idleonwikibot.models.world_1.ore_muncher.ore_munch_food import OreMunchFood
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.places import Place


class OreMunchFoodRepo(Repository[OreMunchFood]):
    """`OreMunch`, keyed `muncher:food`: group `muncher` is the Ore Muncher, row `food` its food."""

    foods = GroupedSection(OreMunchFood, "OreMunch", position="food", group="muncher")
    place = Place("Ore Muncher")

    def is_placeholder(self, key: str, value: OreMunchFood) -> bool:
        """A food that gives nothing at any level is the game's teaser for one not out yet."""
        return value.bonus_per_level == 0
