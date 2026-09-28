"""One of the Coral Kid's upgrades."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class CoralKidUpgrade(Model):
    """An upgrade's text, from entry 25 of the composite ``Spelunky`` list.

    Only the text is in the game's data. The cost, the total level that unlocks
    each upgrade and the bonus per level are computed in the game's code and are
    not carried here.
    """

    #: The position in ``Spelunky[25]``, from 0.
    index: Count
    description: DisplayText

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return str(self.description)
