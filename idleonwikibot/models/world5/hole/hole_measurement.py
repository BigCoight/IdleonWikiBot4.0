"""One of Minau's measurements."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class HoleMeasurement(BonusCurved):
    """A measurement: its bonus, the stat that multiplies it, and its price.

    Five `HolesInfo` entries line up by position: the bonus text (`[54]`), the
    stat that multiplies it (`[52]`, an index into the stat names of `[53]`),
    the resource it is paid in (`[50]`, a slot of the Hole's resources
    `Holes[9]`) and its base bonus (`[55]`). ``MeasurementBaseBonus`` reads the
    base bonus two ways: written with a ``TOT`` suffix it is
    ``value * level / (100 + level)``, approaching the value, and otherwise it
    is ``value * level``. `[49]` and `[51]` are glyphs of an icon font and are
    not carried.
    """

    #: The position, from 0.
    index: Count
    description: DisplayText
    #: `HolesInfo[52]`: which of `HolesInfo[53]` multiplies the bonus.
    stat_index: Count
    #: `HolesInfo[53][stat_index]`, or `None` past the end of that list.
    stat: DisplayText | None
    #: `HolesInfo[50]`: the slot of `Holes[9]` the measurement is paid from.
    cost_resource: Count
    #: `HolesInfo[55]` without its suffix.
    base_bonus: Numeric
    #: Whether `HolesInfo[55]` carries ``TOT``: the bonus approaches
    #: :attr:`base_bonus` rather than growing by it per level.
    approaches_cap: bool

    class Meta:
        match_on = "index"
        hide = ("index", "stat_index")

    def render(self) -> str:
        return str(self.description)

    #: The level a capped measurement is half grown at (``100 + level``).
    CAP_HALF: ClassVar[int] = 100

    def own_curve(self) -> LevelCurve | None:
        """``base × level ÷ (100 + level)`` where it approaches its cap, else ``base`` a level (``Holes("MeasurementBaseBonus")``)."""
        return LevelCurve.decayed(self.base_bonus, self.CAP_HALF) if self.approaches_cap else LevelCurve.per_level(self.base_bonus)
