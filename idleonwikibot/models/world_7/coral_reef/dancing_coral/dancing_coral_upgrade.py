"""One of the Dancing Coral's upgrades."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class DancingCoralUpgrade(BonusCurved, WordsInBonus, KeyedByIndex):
    """A Dancing Coral upgrade: its cost, and the shrine bonus it adds.

    Three entries of the composite ``Spelunky`` list hold the cost, the bonus
    text and the bonus per level, in step; the shrine it raises is row
    ``18 + index`` of ``TowerInfo``. Buying upgrade *i* adds 100 max levels to
    that shrine, and the bonus then grows by :attr:`bonus_per_level` for every
    shrine level above 200.

    **:attr:`cost` is the listed base, not the price a player pays.** The game's
    ``DancingCoralCOST`` rule divides it by a discount that is already above 1
    at discount level 0, so the price shown in game is lower than this number.
    """

    #: The position in ``Spelunky[22]``, from 0. Upgrades are bought in this
    #: order.
    index: Count
    cost: Numeric
    bonus: DisplayText
    bonus_per_level: Numeric
    #: The shrine whose max level the upgrade raises.
    shrine: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.shrine}: {self.bonus}"

    #: The bonus is the level times this.
    level_times: ClassVar[str] = "bonus_per_level"
