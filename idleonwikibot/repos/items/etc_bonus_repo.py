"""The bonus each miscellaneous id grants."""

from __future__ import annotations

from idleonwikibot.repos._core.bonusmap.base import BonusMapRepo
from idleonwikibot.repos._core.places import Place


class EtcBonusRepo(BonusMapRepo):
    """`IDforETCbonus`, the catch-all bonus table.

    Spelled `Etc`. The section is `IDforETCbonus`; an `Ect` spelling is a
    transposition in the reader's name, not in the game's.
    """

    #: An id-to-bonus index an item points at: its item's row carries the bonus to the changelog.
    place = Place("Items", plumbing=True)

    sections = ("IDforETCbonus",)
