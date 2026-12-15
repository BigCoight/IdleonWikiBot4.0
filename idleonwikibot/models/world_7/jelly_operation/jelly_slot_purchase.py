"""What lets the player buy a plot of Jelly Operation slots."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_7.jelly_operation.jelly_slot_source import JellySlotSource


class JellySlotPurchase(Model):
    """One term of ``SlotPurchasesLeft``: the plots the player may buy is their sum.

    ``reference`` is the game's number for the term (a ``JellyUPG`` row, an
    obstruction's place, a legend talent, an Event Shop upgrade) or a bundle's code.
    ``kind`` is ``upgrade`` (its level times its bonus),
    ``obstruction`` (that place's bonus once removed), ``bundle`` (owned: 1),
    ``legend talent`` (its level over ``per``, rounded up, at most ``cap``) or
    ``event shop`` (``each`` for the upgrade owned). ``each`` is None where the
    game's own table gives the amount; ``per`` and ``cap`` are None where a term has none.
    """

    kind: str
    reference: str
    each: Count | None = None
    per: Count | None = None
    cap: Count | None = None

    class Meta:
        match_on = "reference"
        title = "kind"
        hide = ("reference",)

    def render(self) -> str:
        return self.kind

    def by_level(self, title: str) -> JellySlotSource:
        """The term as a source named ``title`` whose level counts: one plot per ``per`` levels, at most ``cap``."""
        return JellySlotSource(kind=self.kind, title=title, how="levels", per=self.per, cap=self.cap)
