"""One of the bonuses Bubba grants."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class BubbaBonus(Model):
    """A bonus from Bubba and what it adds per level.

    Entries 32 and 33 of the composite ``Spelunky`` list, in step. **Entry 0 is
    not a bonus**: it is the meat-slice rate the same panel shows, and is not
    carried. The bonuses are entries 1 to 7, and the Bubba Boon level cycles
    over them.
    """

    #: The position in ``Spelunky[32]``, from 1.
    index: Count
    bonus: DisplayText
    bonus_per_level: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.bonus)
