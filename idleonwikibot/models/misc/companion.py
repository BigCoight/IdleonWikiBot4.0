"""Companion."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric, ShippedName


class Companion(Model):
    """One row of the game's CompanionDB data.

    ``id`` is the monster's registration key, **not text a player ever sees**.
    Typing it as display text despaces it, so ``fm_frog`` is stored and keyed as
    ``fm frog`` and matches nothing in the monster table -- which reports
    `Abacus Frog` and `Bin Goosey` as having no shipped name.
    """

    id: str = column(0)
    desc: DisplayText = column(1)
    bonus: Numeric = column(2)
    x1: Count = column(3)
    x2: Count = column(4)
    x3: Count = column(5)
    x4: Count = column(6)
    x5: Count = column(7)

    #: The companion's shipped name. Companions are monsters, so this comes
    #: from the monster table: `slimeB` is `Glunko The Massive`. Six of them
    #: also exist as item ids meaning something else entirely, which is why
    #: the namespace is stated rather than searched.
    display_name: ShippedName = None

    class Meta:
        width = 8
        match_on = "id"

    def render(self) -> str:
        return str(self.id)
