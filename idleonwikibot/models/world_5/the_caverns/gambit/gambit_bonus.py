"""One of the Gambit's bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Flag, Numeric


class GambitBonus(Model):
    """A Gambit bonus: what it gives, and whether it grows with the points.

    `HolesInfo[71]`, one ``|``-separated string per bonus:
    ``value|grows|note|description``. ``GambitBonuses`` gives the value times
    ``log10(points)`` where ``grows`` is 1, and the value otherwise; bonus 0 is
    computed from the points alone. The points each bonus needs are
    ``GambitPtsREQ``, a formula in code.
    """

    #: The position in `HolesInfo[71]`, from 0.
    index: Count
    #: Field 0.
    value: Numeric
    #: Field 1.
    grows_with_points: Flag
    #: Field 2, or `None` where the game writes ``no``.
    note: DisplayText | None
    #: Field 3.
    description: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)
