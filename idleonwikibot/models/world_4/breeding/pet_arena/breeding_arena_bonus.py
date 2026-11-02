"""One rung of the Arena's bonus ladder."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import TermRead
from idleonwikibot.models._core.types import Count, DisplayText


class ArenaReading(StrEnum):
    """Which arena bonuses a stat formula's term reads: the arena's own, or the crucible's."""

    ARENA = "arena"
    CRUCIBLE = "crucible"


class BreedingArenaBonus(Model):
    """What reaching an arena wave rank unlocks.

    `LabMainBonusDESC` is a flat list of descriptions whose only identity is
    position, so `rank` is that position.

    **The game writes these in capitals and they are kept that way.** `.title()`
    is the transformation `types.titlecase` warns about: it capitalises the first
    *character* of a word, so `UNLOCKS_3RD_MOB` comes out `Unlocks 3Rd Mob`.
    Casing is presentation and belongs to whatever renders it.
    """

    rank: Count
    description: DisplayText
    #: The Arena round that unlocks it: entry ``rank`` of the ``RANDOlist``
    #: list ``round_for_pet_unlock_bonus``, which the screen draws as "ROUND n".
    round: Count | None = None
    #: Whether it belongs to the Crucible Mode (the Arena's harder second mode),
    #: whose own round is entry ``rank - arena bonuses`` of its list.
    crucible: bool = False

    class Meta:
        match_on = "rank"

    def render(self) -> str:
        return f"{self.rank}: {self.description}"

    def term_read(self, reading: str) -> TermRead | None:
        """The bonus by its rank, where it is the named arena's."""
        if self.crucible != (ArenaReading(reading) is ArenaReading.CRUCIBLE):
            return None
        return TermRead(keys=[(self.rank, None)], words=[str(self.description)])
