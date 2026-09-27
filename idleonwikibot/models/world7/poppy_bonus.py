"""One of the bonuses Poppy grants."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class PoppyBonus(Model):
    """A bonus of Poppy's, as the side panel of her screen labels it.

    ``Owlz`` rows 10 to 16, column 4. **That column is not the upgrade's own in
    the same row**: the side panel draws column 4 of rows 9 to 16 as a list of
    its own, and rows 10 to 16 are the seven bonuses the game's ``RooBonuses``
    rule computes, in order. The amounts are computed in code and are not
    carried.
    """

    #: Which of Poppy's bonuses, from 0: ``Owlz`` row ``index + 10``.
    index: Count
    bonus: DisplayText

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return str(self.bonus)
