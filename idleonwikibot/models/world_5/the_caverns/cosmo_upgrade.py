"""One Cosmo upgrade."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class CosmoUpgrade(BonusCurved, WordsInDescription):
    """A Cosmo upgrade, and what one level of it gives.

    Named by the game's own rules rather than inferred: it multiplies
    ``CosmoUpgrades[g][i][0]`` by ``save.Holes[4 + g][i]``, which is the level,
    and draws ``[2]`` as the heading and ``[3]`` as the body.

    **Column 1 is the literal ``0`` on all 33 rows and nothing reads it**, so it
    is not carried. Repeating a constant into the export would look like data.
    """

    #: Which of the section's three lists this came from. The game reads this
    #: upgrade's level from ``save.Holes[4 + group]``.
    group: Count
    #: Position within the group, and the number the level array is indexed by.
    index: Count

    #: What one level gives. The bonus is the level times this.
    bonus_per_level: Numeric = column(0)
    name: DisplayText = column(2)
    description: DisplayText = column(3)

    #: How many times the upgrade can be enhanced past its one conjured level
    #: (``EnhanceMaxLV``: `HolesInfo[56 + group][index]`), or `None` where that
    #: list does not reach.
    enhance_max_level: Count | None = None

    class Meta:
        width = 4
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.group}.{self.index} {self.name}"

    #: The majik whose bonus compounds rather than adds: ``CosmoBonusQTY(2, 1)``
    #: is ``floor(max(1, 3 ** level))``, where every other is its column 0
    #: times the level.
    COMPOUNDING: ClassVar[dict[tuple[int, int], int]] = {(2, 1): 3}

    def own_curve(self) -> LevelCurve | None:
        """The level times this, or a power of the level for the one that compounds
        (``Holes("CosmoBonusQTY")``)."""
        compounds = self.COMPOUNDING.get((int(self.group), int(self.index)))
        if compounds is not None:
            return LevelCurve(kind="power", per=float(compounds))
        return LevelCurve.per_level(self.bonus_per_level)
