"""The bonus each miscellaneous id grants."""

from __future__ import annotations

from idleonwikibot.repos._core.bonusmap.base import BonusMapRepo
from idleonwikibot.repos._core.places import Place


class EtcBonusRepo(BonusMapRepo):
    """`IDforETCbonus`, the catch-all bonus table.

    Spelled `Etc`. The section is `IDforETCbonus`; an `Ect` spelling is a
    transposition in the reader's name, not in the game's.
    """

    place = Place("Items")

    sections = ("IDforETCbonus",)
