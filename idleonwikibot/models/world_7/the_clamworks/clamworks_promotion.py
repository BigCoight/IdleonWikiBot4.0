"""One promotion bonus of the Clamworks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class ClamworksPromotion(Model):
    """A bonus the Clamworks grants at a Worker Class level.

    Entry 30 of the composite ``Spelunky`` list. Entry *i* is granted once the
    Worker Class level is past *i*, so the level that grants it is the index
    plus one.
    """

    #: The position in ``Spelunky[30]``, from 0.
    index: Count
    #: The promotion that grants it: ``Thingies("ClamWorkBonus", i)`` is 1 while
    #: the promotions reached (``OptionsListAccount[464]``) exceed ``i``.
    promotion: Count
    bonus: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.bonus)
