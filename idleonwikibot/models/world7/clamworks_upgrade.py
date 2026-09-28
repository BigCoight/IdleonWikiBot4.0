"""One upgrade of the Clamworks."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ClamworksUpgrade(Model):
    """A Clamworks upgrade: its text, its bonus per level, and its cost growth.

    Entries 27, 28 and 29 of the composite ``Spelunky`` list, in step. The
    upgrades' names are in no list and no code literal of the game, so the
    index is the identity.
    """

    #: The position in ``Spelunky[27]``, from 0.
    index: Count
    description: DisplayText
    #: What one level adds, which the game's ``ClamBonuses`` rule multiplies by
    #: the upgrade's level.
    bonus_per_level: Numeric
    #: The base the game's ``Clam_Cost`` rule raises to the upgrade's level.
    cost_growth: Numeric

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return str(self.description)
