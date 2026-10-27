"""One rank of Sneak Mastery."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class SneakingMastery(Model):
    """One entry of `RANDOlist[101]`: the line a Sneak Mastery rank unlocks.

    The mastery screen draws entry *i* while `OptionsListAccount[232]` exceeds
    *i*, and "MASTERY_<i+1>_REQUIRED..." otherwise. It draws seven; the list holds
    eight. The line is the game's own, `{` and all: where it divides into the
    wiki's two columns is the wiki's reading, not the game's.
    """

    #: `index + 1`: the mastery rank that shows the line.
    rank: Count
    bonus: DisplayText

    class Meta:
        match_on = "rank"

    def render(self) -> str:
        return f"{self.rank}: {self.bonus}"
