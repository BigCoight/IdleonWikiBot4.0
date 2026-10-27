"""The bonus each card *set* id grants."""

from __future__ import annotations

from idleonwikibot.repos._core.bonusmap.base import BonusMapRepo
from idleonwikibot.repos._core.places import Place


class CardSetBonusRepo(BonusMapRepo):
    """`IDforCardSETbonus`, keyed by the id a card set's row points at.

    Thirteen entries, one per set, and the only one of the three tables that
    starts at 0.
    """

    place = Place("Card Sets")

    sections = ("IDforCardSETbonus",)
