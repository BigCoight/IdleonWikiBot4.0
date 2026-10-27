"""What completing a world's tasks unlocks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count


class TaskUnlock(Model):
    """One unlocked recipe: the item, and where it sits on the anvil."""

    item: str = at(0)
    tab: Count = at(1)
    recipe: Count = at(2)

    class Meta:
        width = 3
        match_on = "item"

    def render(self) -> str:
        return f"{self.item} (tab {self.tab}, recipe {self.recipe})"


class TaskUnlocks(Model):
    """A world's unlocks, in the merit tiers the game groups them into."""

    world: Count
    #: One list per tier, in the game's order. A tier is a position, so the
    #: nesting is kept rather than flattened.
    tiers: list[list[TaskUnlock]] = []

    class Meta:
        match_on = "world"

    def render(self) -> str:
        return f"World {self.world}: {sum(len(t) for t in self.tiers)} unlocks"
