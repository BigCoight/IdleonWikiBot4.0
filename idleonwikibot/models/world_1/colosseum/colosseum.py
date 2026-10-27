"""One colosseum and the waves it sends."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, Numeric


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
        match_on = "monster"

    def render(self) -> str:
        return f"{self.quantity}x {self.monster}"


class Colosseum(Model):
    """A colosseum, its statistics, and its waves in order.

    `ColosseumInfo` and `ColosseumWaves` are joined by position -- the *n*th row
    of each is the same colosseum -- and neither carries a name, so the name
    comes from `overrides/tables/colosseums.toml`.

**Every one of the fifteen statistics is named by the developer's own
    notes**, which is the first thing that has said anything about them: no rule
    in the deciphered logic reads `ColosseumInfo` at all, and the fork's
    `colMap`, `infoX` and `bronzeNode` were somebody's reading of the numbers
    rather than the game's own word.

    **`c1`, `c2` and `c3` are the developer's labels for the three tiers** and
    are kept as they wrote them. Reading them as bronze, silver and gold would
    join two namings on nothing but their order.

    The three that are named are named by what they hold: three ascending coin
    rewards against a colosseum that awards bronze, silver and gold. That is a
    reading of the contents rather than of a rule, and it is the weaker kind of
    evidence, but a list of three ascending prizes on a three-medal event is a
    statement about the list and not a coincidence of length.
    """

    name: str
    #: The developer's notes: `entry map`.
    entry_map: Numeric = at(0)
    #: The developer's notes: `Node for Entry Map`.
    entry_node: Numeric = at(1)
    #: The developer's notes: `colosseum map`.
    arena_map: Numeric = at(2)
    #: The developer's notes: `key cost`.
    key_cost: Numeric = at(3)
    #: The developer's notes: `X-coord of info`.
    info_x: Numeric = at(4)
    #: The developer's notes: `Y-coord of info`.
    info_y: Numeric = at(5)
    #: The three coin rewards, ascending. Named from their contents, not from a
    #: rule -- see the class docstring.
    bronze_score: Numeric = at(6)
    silver_score: Numeric = at(7)
    gold_score: Numeric = at(8)
    #: The developer's notes: `Node for c1`.
    c1_node: Numeric = at(9)
    #: The developer's notes: `Node for c2`.
    c2_node: Numeric = at(10)
    #: The developer's notes: `Node for c3`.
    c3_node: Numeric = at(11)
    #: The developer's notes: `X for c1`.
    c1_x: Numeric = at(12)
    #: The developer's notes: `X for c2`.
    c2_x: Numeric = at(13)
    #: The developer's notes: `X for c3`.
    c3_x: Numeric = at(14)

    #: One list per wave, in the order they are sent.
    waves: list[list[ColosseumEnemy]] = []

    class Meta:
        width = 15
        match_on = "name"
        hide = ("key_cost",)

    def render(self) -> str:
        return f"{self.name}: {len(self.waves)} waves"
