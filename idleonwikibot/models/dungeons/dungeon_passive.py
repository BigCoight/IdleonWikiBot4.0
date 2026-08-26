"""The passive bonuses a dungeon run can roll."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import DisplayText, Numeric


class DungeonPassive(Model):
    """One passive: what it does, and how it grows.

    The effect's text uses `@` where a line breaks, which is the game's own
    marker and not part of the name.
    """

    effect: DisplayText = at(0)
    x1: Numeric = at(1)
    x2: Numeric = at(2)
    #: `decay`, `add` and friends -- the game's own word for how the bonus scales.
    scaling: DisplayText = at(3)
    #: The stat the bonus applies to, or the game's blank `_`.
    stat: DisplayText = at(4)
    level_up_text: DisplayText = at(5)

    class Meta:
        width = 6
        leaf = True
        match_on = "effect"

    def render(self) -> str:
        return str(self.effect)


class DungeonPassiveSet(Model):
    """The passives one source offers.

    Two sources, two sections: `DungPassiveStats` is the dungeon's own and
    `DungPassiveStats2` is the Flurbo shop's. They are the same shape, so the
    source is the key rather than a field on every row.
    """

    source: str
    passives: list[DungeonPassive] = []

    class Meta:
        match_on = "source"

    def render(self) -> str:
        return f"{self.source}: {len(self.passives)} passives"
