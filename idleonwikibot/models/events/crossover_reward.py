"""One tier of the Idle Skilling Crossover rewards."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class CrossoverDrop(Model):
    """An item a tier drops: ``times`` drops of ``quantity``."""

    item: str
    #: The quantity, or `None` where the code computes it.
    quantity: Numeric | None = None
    quantity_computed: str | None = None
    #: How many drops the loops around it make, or `None` where a loop's count
    #: is not a literal.
    times: Count | None = 1
    times_computed: str | None = None


class CrossoverReward(Model):
    """What one tier of the Idle Skilling Crossover code hands out.

    Read off the reward branch (``facts.events.crossover_rewards``): each tier's
    drops, the ``OptionsListAccount`` slots it raises (74, the arcade's balls)
    and those it sets (121 is set to the days until the next tier can be
    claimed, by the dialogue beside it).
    """

    tier: Count
    drops: list[CrossoverDrop] = []
    raises: dict[str, Numeric] = {}
    sets: dict[str, Numeric] = {}

    class Meta:
        match_on = "tier"

    def render(self) -> str:
        return f"tier {self.tier}: " + ", ".join(one.item for one in self.drops)
