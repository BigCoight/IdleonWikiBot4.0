"""One lab bonus."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class LabBonus(Model):
    """A lab bonus: where it sits on the board, and what it gives on and off.

    The table is in two pieces. `LabMainBonus` holds bonuses 0 to 13 and four
    more live in `NinjaInfo`, which is a ragged section of unrelated rows. They
    are found by shape and numbering -- eight columns whose first continues the
    main table's -- rather than by 3.0's `12 + 11 + 1 - 1` offset arithmetic,
    whose `- 1` carried the comment "comes from the getFromSplitArray not
    recognising the actual array".
    """

    number: Count = at(0)
    x: Count = at(1)
    y: Count = at(2)
    #: How far the bonus reaches on the board.
    reach: Count = at(3)
    bonus_off: Numeric = at(4)
    bonus_on: Numeric = at(5)
    name: DisplayText = at(6)
    description: DisplayText = at(7)

    class Meta:
        width = 8
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
