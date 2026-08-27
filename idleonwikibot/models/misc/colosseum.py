"""One colosseum and the waves it sends."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, Numeric


class ColosseumEnemy(Model):
    """One monster in a wave: which, how many, where, and what it scores.

    All four columns are named, and 3.0 named them too. The quantity is column
    1, not column 2 -- column 2 is the platform the monster stands on, and its
    values run 0 to 4 where the quantities run 8 to 20.
    """

    monster: str = at(0)
    quantity: Count = at(1)
    #: Which platform of the arena the monster stands on.
    platform: Count = at(2)
    base_score: Count = at(3)

    class Meta:
        width = 4
        leaf = True
        match_on = "monster"

    def render(self) -> str:
        return f"{self.quantity}x {self.monster}"


class Colosseum(Model):
    """A colosseum, its statistics, and its waves in order.

    `ColosseumInfo` and `ColosseumWaves` are joined by position -- the *n*th row
    of each is the same colosseum -- and neither carries a name, so the name
    comes from `overrides/colosseums.toml`.

    Eleven of the fifteen statistics are unnamed. 3.0 named none of them either:
    its model read them as a positional list. They are asked about as columns of
    `ColosseumInfo`.
    """

    name: str
    x1: Numeric = at(0)
    x2: Numeric = at(1)
    x3: Numeric = at(2)
    x4: Numeric = at(3)
    x5: Numeric = at(4)
    x6: Numeric = at(5)
    #: The three coin rewards, ascending.
    reward_1: Numeric = at(6)
    reward_2: Numeric = at(7)
    reward_3: Numeric = at(8)
    x7: Numeric = at(9)
    x8: Numeric = at(10)
    x9: Numeric = at(11)
    x10: Numeric = at(12)
    x11: Numeric = at(13)
    x12: Numeric = at(14)

    #: One list per wave, in the order they are sent.
    waves: list[list[ColosseumEnemy]] = []

    class Meta:
        width = 15
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {len(self.waves)} waves"
