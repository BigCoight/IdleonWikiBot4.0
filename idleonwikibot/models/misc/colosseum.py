"""One colosseum and the waves it sends."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, Numeric


class ColosseumEnemy(Model):
    """One monster in a wave: which, how many, where, and what it scores.

    All four columns are named. **The quantity is column 1, not column 2** --
    column 2 is the platform the monster stands on, and its values run 0 to 4
    where the quantities run 8 to 20.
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
    comes from `overrides/tables/colosseums.toml`.

    **Twelve of the fifteen statistics are unnamed, and the fork's names for
    them are not evidence.** No rule in the deciphered logic reads
    `ColosseumInfo` at all, so `colMap`, `infoX`, `bronzeNode` and the rest are
    somebody's reading of the numbers rather than the game's own word --
    `bronzeX` is 665 on Dewdrop, which is also that colosseum's first wave's
    `base_score`. They stay `xN` and are asked about as columns of
    `ColosseumInfo`.

    The three that are named are named by what they hold: three ascending coin
    rewards against a colosseum that awards bronze, silver and gold. That is a
    reading of the contents rather than of a rule, and it is the weaker kind of
    evidence, but a list of three ascending prizes on a three-medal event is a
    statement about the list and not a coincidence of length.
    """

    name: str
    x1: Numeric = at(0)
    x2: Numeric = at(1)
    x3: Numeric = at(2)
    x4: Numeric = at(3)
    x5: Numeric = at(4)
    x6: Numeric = at(5)
    #: The three coin rewards, ascending. Named from their contents, not from a
    #: rule -- see the class docstring.
    bronze_score: Numeric = at(6)
    silver_score: Numeric = at(7)
    gold_score: Numeric = at(8)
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
