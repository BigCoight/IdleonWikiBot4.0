"""One upgrade of the Cove."""

from __future__ import annotations

from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric


class CoveUpgrade(BonusCurved):
    """One upgrade of the Cove, from four `RandoListo2` entries by position.

    Entries 11 to 14 are 24 wide and line up: name, description, the bonus a
    level adds (``Cglunko_upgBon``: the level times it) and the base of the
    cost curve (``Cglunko_upgCost``: it raised to the level, plus the level).
    The Cove screen shows twelve to a page, so upgrade *i* is on page
    ``i // 12``. ``{`` in the description is where the game writes the bonus.

    The game names an upgrade it has not made ``IDK_Broh``; that row is the
    game's and is kept.
    """

    #: The position in the four lists, from 0.
    index: Count
    #: The Cove screen's page, 0 or 1.
    page: Count
    name: DisplayText
    description: DisplayText
    #: `RandoListo2[13]`: what one level adds.
    bonus_per_level: Numeric
    #: `RandoListo2[14]`: the base the cost raises to the level.
    cost_base: Numeric

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return str(self.name)

    def own_curve(self) -> LevelCurve | None:
        """The bonus is the level times this."""
        return LevelCurve.per_level(self.bonus_per_level)
