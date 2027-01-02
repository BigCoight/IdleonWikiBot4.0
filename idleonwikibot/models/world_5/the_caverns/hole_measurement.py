"""One of Minau's measurements."""

from __future__ import annotations

from typing import Annotated, ClassVar

from pydantic import BeforeValidator

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric

#: The suffix that makes a base bonus approach its value instead of growing by it (``MeasurementBaseBonus``).
APPROACHES = "TOT"


def _without_suffix(written: object) -> object:
    """The base bonus as it ships (``45TOT``) without its suffix."""
    return written.removesuffix(APPROACHES) if isinstance(written, str) else written


def _has_suffix(written: object) -> object:
    """Whether the base bonus as it ships (``45TOT``) carries the suffix; a value already read passes as it is."""
    return written.endswith(APPROACHES) if isinstance(written, str) else written


class HoleMeasurement(BonusCurved, WordsInDescription, KeyedByIndex):
    """A measurement: its bonus, the stat that multiplies it, and its price.

    Five ``HolesInfo`` entries line up by position: the bonus text (``MeasurementBonuses``), the stat that
    multiplies it (``MeasurementBonusTOTAL``, an index into ``MeasurementStatNames``), the resource it is paid in
    (``CanWeAffordMeasurement``, a slot of the Hole's resources ``Holes[9]``) and its base bonus
    (``MeasurementBaseBonus``). ``MeasurementBaseBonus`` reads the
    base bonus two ways: written with a ``TOT`` suffix it is
    ``value * level / (100 + level)``, approaching the value, and otherwise it
    is ``value * level``. `[49]` and `[51]` are glyphs of an icon font and are
    not carried.
    """

    #: The position, from 0.
    index: Count
    description: DisplayText
    #: Which of ``MeasurementStatNames`` multiplies the bonus.
    stat_index: Count
    #: The slot of ``Holes[9]`` the measurement is paid from.
    cost_resource: Count
    #: ``MeasurementBaseBonus`` without its suffix.
    base_bonus: Annotated[Numeric, BeforeValidator(_without_suffix)]
    #: Whether ``MeasurementBaseBonus`` carries ``TOT``: the bonus approaches
    #: :attr:`base_bonus` rather than growing by it per level.
    approaches_cap: Annotated[bool, BeforeValidator(_has_suffix)]

    class Meta:
        match_on = "index"
        hide = ("index", "stat_index")
        costs = (Cost(
            formula="250 * pow(1.6, {index} - 6 * floor({index} / 10)) * (1 + L / 5) * pow(1.1, L)", repeats=("cost_resource",),
        ),)

    def render(self) -> str:
        return str(self.description)

    #: The level a capped measurement is half grown at (``100 + level``).
    CAP_HALF: ClassVar[int] = 100

    def own_curve(self) -> LevelCurve | None:
        """``base × level ÷ (100 + level)`` where it approaches its cap, else ``base`` a level (``Holes("MeasurementBaseBonus")``)."""
        return LevelCurve.decayed(self.base_bonus, self.CAP_HALF) if self.approaches_cap else LevelCurve.per_level(self.base_bonus)


class MeasurementStat(Model):
    """One of ``MeasurementStatNames``: what a measurement's stat index names."""

    index: Count
    name: DisplayText

    class Meta:
        hide = ("index",)


