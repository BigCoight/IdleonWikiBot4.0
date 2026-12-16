"""The bonus each card id grants."""

from __future__ import annotations

from idleonwikibot.repos._core.bonusmap.base import BonusMapRepo
from idleonwikibot.repos._core.places import Place


class CardBonusRepo(BonusMapRepo):
    """`IDforCardBonus`, keyed by the id a card's row points at.

    `CardRepo` carries a card's bonus id; this is what that id means. The two are
    deliberately not joined here -- a card's displayed bonus also needs its star
    level, which lives on the card, so the join belongs where both are in hand.
    """

    #: An id-to-bonus index a card points at: its card's row carries the bonus to the changelog.
    place = Place("Cards", plumbing=True)

    sections = ("IDforCardBonus",)
