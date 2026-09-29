"""One land rank upgrade."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, Numeric


class FarmingLandRankUpgrade(Model):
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

    #: From the game's code (``core.extract.farming_rules``): ``None`` where the
    #: bonus is the value per level, else the curve's most, as a multiple of
    #: the value, and the level at which it is half grown.
    curve_most: Numeric | None = None
    curve_half: Numeric | None = None

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
