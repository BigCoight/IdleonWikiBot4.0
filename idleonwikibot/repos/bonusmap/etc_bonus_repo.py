"""The bonus each miscellaneous id grants."""

from __future__ import annotations

from idleonwikibot.repos.bonusmap.base import BonusMapRepo


class EtcBonusRepo(BonusMapRepo):
    """`IDforETCbonus`, the catch-all bonus table.

    Spelled `Etc`, where 3.0 called the class `EctBonusRepo`. The section is
    `IDforETCbonus` and the fork's own alias was `IdEctBonus`, so the
    transposition was in 3.0's name rather than in the game's.
    """

    sections = ("IDforETCbonus",)
