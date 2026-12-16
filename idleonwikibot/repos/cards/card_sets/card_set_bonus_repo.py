"""The bonus each card *set* id grants."""

from __future__ import annotations

from idleonwikibot.repos._core.bonusmap.base import BonusMapRepo
from idleonwikibot.repos._core.places import Place


class CardSetBonusRepo(BonusMapRepo):
    """`IDforCardSETbonus`, keyed by the id a card set's row points at.

    Thirteen entries, one per set, and the only one of the three tables that
    starts at 0.
    """

    #: An id-to-bonus index a card set points at: its set's row carries the bonus to the changelog.
    place = Place("Card Sets", plumbing=True)

    sections = ("IDforCardSETbonus",)
