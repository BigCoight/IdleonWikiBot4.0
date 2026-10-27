"""One book of the Talent Book Library's VIP shelf."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class TalentLibraryVip(Model):
    """A VIP book: the talent it holds and the membership it needs.

    Book *i* is talent `TalentOrder[641 + i]`, named by `TalentIconNames`, and
    is checked out once VIP membership reaches `RANDOlist[57][i]` per cent. The
    shelf holds at most seven books; the eighth value of the list is the game's
    `999999` and is no book.
    """

    index: Count
    #: The talent's id, an index into `TalentIconNames`.
    talent_id: Count
    talent_name: DisplayText
    #: VIP membership, in per cent, at which the book is checked out.
    membership_required: Numeric

    class Meta:
        match_on = "talent_id"
        hide = ("index", "talent_id")

    def render(self) -> str:
        return f"{self.talent_name}: {self.membership_required}%"
