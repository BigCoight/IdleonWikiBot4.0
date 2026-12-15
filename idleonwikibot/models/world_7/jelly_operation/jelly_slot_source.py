"""One thing that lets the player buy plots of Jelly Operation slots, by its name."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class JellySlotSource(Model):
    """A term of ``SlotPurchasesLeft`` with the name the game gives what it reads.

    ``kind`` is the term's (`JellySlotPurchase`); ``title`` the upgrade's,
    obstruction's, legend talent's or Event Shop upgrade's name, or the bundle's
    code, whose asset is ``picture``. ``how`` is when it gives: ``level`` (``each``
    per level), ``levels`` (one per ``per`` levels), ``removed`` (``each`` once
    the obstruction is removed), ``bought`` (``each`` once bought) or ``owned``
    (one once the bundle is owned: the game counts an owned bundle as 1).
    ``cap`` is the most it gives where it stops (an upgrade at its max level, a
    legend talent's cap).
    """

    kind: str
    title: str
    how: str
    picture: str | None = None
    each: Numeric | None = None
    per: Count | None = None
    cap: Numeric | None = None

    class Meta:
        match_on = "title"
        title = "title"

    def render(self) -> str:
        return self.title
