"""One of the Emperor's bonuses."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.term_row import TermKey, WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class EmperorBonus(BonusCurved, WordsInBonus):
    """A bonus the Emperor grants, and every position that grants it.

    The section is three parallel lists rather than a table of rows: the first
    holds the text, the second the value, and the third is 48 bonus ids. The
    game reads all three together::

        entry = EmperorBon[2][n]
        DNSM.EmperorBon[entry] += EmperorBon[1][entry]

    -- so the third list says *which* bonus a position grants and the second
    says how much it adds. ``awarded_at`` is that third list read the other way
    round, which loses nothing: every one of the 48 positions belongs to exactly
    one of these twelve rows.

    What a position *is* -- an Emperor level, a win, something else -- the bundle
    does not say. It is a position in that list and the field says only that.
    """

    #: The number the third list holds, and the slot the game accumulates into.
    id: Count
    bonus: DisplayText
    #: How much one grant of this bonus adds.
    value: Numeric
    #: Positions in ``EmperorBon[2]`` that grant this bonus, lowest first.
    awarded_at: list[Count]

    class Meta:
        match_on = "id"
        hide = ("id",)

    def render(self) -> str:
        return f"{self.id}: {self.bonus} ({self.value})"

    #: This much each time the bonus is awarded (``Thingies("EmperorBon")``).
    level_times: ClassVar[str] = "value"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """An emperor bonus grows with each award."""
        return BonusFace(text=text, curve=counted(self.bonus_curve, "award"))

    def term_keys(self) -> list[tuple[TermKey, int | None]]:
        """The key a stat formula's term finds the row by: its ``id``."""
        return [(self.id, None)]
