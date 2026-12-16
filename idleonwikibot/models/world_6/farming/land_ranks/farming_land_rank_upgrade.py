"""One land rank upgrade."""

from __future__ import annotations

from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class FarmingLandRankUpgrade(BonusCurved, WordsInDescription, KeyedByIndex):
    """A farming land rank upgrade, from four `NinjaInfo` entries by position.

    ``{`` in the description is where the game writes the bonus.
    """

    #: Position in the four lists, which is the upgrade's place in the grid,
    #: five to a row.
    index: Count
    #: `NinjaInfo[34]`.
    name: DisplayText
    #: `NinjaInfo[35]`.
    description: DisplayText
    #: `NinjaInfo[36]`. The game's `LankRankUpgBonus` multiplies it by the
    #: upgrade's level; how depends on the upgrade.
    value: Numeric
    #: `NinjaInfo[37]`: the total land rank below which the upgrade cannot be
    #: bought.
    rank_required: Count

    #: From the game's code (``facts.world_6.farming.land_ranks.farming_rules``): ``None`` where the
    #: bonus is the value per level, else the curve's most, as a multiple of
    #: the value, and the level at which it is half grown.
    curve_most: Numeric | None = None
    curve_half: Numeric | None = None

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)

    def own_curve(self) -> LevelCurve | None:
        """The value a level, or ``most × value × level ÷ (half + level)``."""
        return LevelCurve.per_level(self.value) if self.curve_most is None or self.curve_half is None else LevelCurve.decayed(self.curve_most * self.value, self.curve_half)
