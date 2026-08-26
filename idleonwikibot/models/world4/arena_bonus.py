"""One rung of the Arena's bonus ladder."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class ArenaBonus(Model):
    """What reaching an arena wave rank unlocks.

    `LabMainBonusDESC` is a flat list of descriptions whose only identity is
    position, so `rank` is that position.

    The game writes these in capitals and 4.0 keeps them. 3.0 called `.title()`
    on each, which is the transformation `types.titlecase` warns about: it
    capitalises the first *character* of a word, so `UNLOCKS_3RD_MOB` was
    published as `Unlocks 3Rd Mob`. Casing is presentation and belongs to
    whatever renders it.
    """

    rank: Count
    description: DisplayText

    class Meta:
        match_on = "rank"

    def render(self) -> str:
        return f"{self.rank}: {self.description}"
