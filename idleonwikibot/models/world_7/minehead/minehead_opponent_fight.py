"""A Depth Charge opponent's hit points and depth charges."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class MineheadOpponentFight(Model):
    """What an opponent fights with, by its place in the fight order.

    **The depth charges are a new account's.** ``Minehead("Mines_Opp")``
    subtracts one each for Super Bit 66, Cloud Bonus 41 and Emporium bonus 45
    (each counted at most once); this is the count with none of them.
    """

    #: The place in the fight order, from 0 (`MineheadOpponent`'s ``position``).
    position: Count
    #: ``Minehead("MaxHP_Opp", position)``, with the server's ``A_MineHP``.
    hit_points: Numeric
    #: ``Minehead("Mines_Opp", position)`` with none of the three bonuses.
    depth_charges: Count

    class Meta:
        match_on = "position"
        hide = ("position",)

    def render(self) -> str:
        return f"{self.position}: {self.hit_points:g} HP, {self.depth_charges} charges"
