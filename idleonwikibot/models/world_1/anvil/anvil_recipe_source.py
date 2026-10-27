"""Where an anvil recipe is unlocked."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class RecipeSourceKind(StrEnum):
    """How a recipe is unlocked."""

    #: A monster's own drop list.
    Monster = "Monster"
    #: A shared drop table, which many monsters roll.
    Table = "Table"
    #: A world's task unlocks (``TaskUnlocks``).
    TaskUnlock = "TaskUnlock"
    #: A purchase of a world's Merit Shop recipe item.
    MeritShop = "MeritShop"
    #: A quest's reward, or a drop the code makes when a quest starts.
    Quest = "Quest"
    #: An item used, with a chance.
    Item = "Item"
    #: An Equinox dream completed.
    Equinox = "Equinox"
    #: Unlocked from the start: the tab's first recipes.
    Start = "Start"
    #: Crafting another recipe on the anvil, outside the tutorial.
    Crafting = "Crafting"
    #: An achievement completed.
    Achievement = "Achievement"
    #: A map entered.
    Map = "Map"


class RecipeSource(Model):
    """One way to unlock a recipe."""

    kind: RecipeSourceKind
    #: The monster, table, NPC, item or map's internal name, the crafted recipe's item, or the
    #: achievement's name; empty for a task unlock or the start of a tab.
    reference: str = ""
    #: The quest's internal name, or its index in the NPC's dialogue where only that is known.
    quest: str = ""
    #: The world (from 0) of a task unlock or Merit Shop.
    world: Count | None = None
    #: The Merit Shop purchase (from 1), the task unlock tier (from 0) or the Equinox dream (from 1).
    order: Count | None = None
    #: The drop's chance, where it has one.
    chance: Numeric | None = None

    class Meta:
        hide = ("order", "reference")


class AnvilRecipeSources(Model):
    """Every source of the recipe at ``recipe`` (from 0) on anvil tab ``tab`` (from 0)."""

    tab: Count
    recipe: Count
    sources: list[RecipeSource] = []

    class Meta:
        match_on = "key"
        hide = ("sources",)

    @property
    def key(self) -> str:
        return f"{self.tab}:{self.recipe}"

    def render(self) -> str:
        return f"{self.key}: " + ", ".join(f"{one.kind.value} {one.reference}".strip() for one in self.sources)
