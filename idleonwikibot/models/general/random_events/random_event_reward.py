"""One item a random event's boss can drop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class RandomEventReward(Model):
    """A random event's unique drop, and its odds.

    The event's boss is `RANDOlist[81][event]` and its unique items are
    `RANDOlist[82 + event]`. Each item drops when `randomInt(1, RandoMap[item])`
    comes up `1`, so `one_in` is the denominator of the chance, not a
    percentage: `80` is 1.25%.

    The event's other rewards are rolls in code and the wiki's "Task" column
    is the wiki's own; neither is here.
    """

    #: The item's internal id.
    item: str
    #: The drop is a 1 in `one_in` chance.
    one_in: Count
    #: Which event: the position in `RANDOlist[81]`.
    event: Count
    #: The event boss's monster id.
    boss: str
    #: The chance the boss's kill drops a dungeon credit or a flurbo, and how many, before drop rate.
    credit_chance: Numeric | None = None
    credit_quantity: Numeric | None = None
    flurbo_chance: Numeric | None = None
    flurbo_quantity: Numeric | None = None

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.item}: 1 in {self.one_in} from {self.boss}"
