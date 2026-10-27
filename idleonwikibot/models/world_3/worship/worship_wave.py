"""One wave of a Worship tower-defence trial."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count


class WorshipWave(Model):
    """One wave of `WorshipInfo`: how many enemies, and what kind.

    `WorshipInfo` is eight trials of thirty waves, each wave `[count, rank,
    size, colour]`. The game reads `WorshipInfo[trial][wave]` for the map's
    trial and scales the count and rank further by the wave's tier; those
    adjustments are code and are not applied here.

    The rank names and colour properties on the wiki are the wiki's own. The
    game maps `colour` only to a font on the wave readout (1-4 each have one,
    anything else keeps the default), so the value is published as a number.
    """

    #: Which trial: the first index of `WorshipInfo`.
    trial: Count
    #: Which wave of the trial: the second index.
    wave: Count
    #: How many enemies the wave sends.
    count: Count = at(0)
    #: The enemies' rank, which raises their health.
    rank: Count = at(1)
    #: Index into the game's size names (`Null`, `Zoomo`, `Normo`, `Largo`,
    #: `Gigao`).
    size: Count = at(2)
    #: Picks the readout's font colour.
    colour: Count = at(3)

    class Meta:
        width = 4

    def render(self) -> str:
        return f"trial {self.trial} wave {self.wave}: {self.count} x rank {self.rank}"
