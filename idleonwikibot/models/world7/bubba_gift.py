"""One of Bubba's gifts."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class BubbaGift(Model):
    """A gift: its name, what it does, and the number its passive uses.

    Entries 39, 40 and 41 of the composite ``Spelunky`` list, in step. The
    description holds two parts separated by an ``@`` line break around a mark
    of the game's own: the passive bonus while the gift is selected, then what
    it does when triggered.
    """

    #: The position in ``Spelunky[39]``, from 0.
    index: Count
    name: DisplayText
    description: DisplayText
    #: What fills the ``{`` or ``}`` of the passive bonus, before the game's
    #: ``GiftPassiveBonus`` rule multiplies it.
    bonus: Numeric

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
