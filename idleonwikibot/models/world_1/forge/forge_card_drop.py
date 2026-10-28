"""What taking bars out of the forge rolls for a card."""

from __future__ import annotations

import math

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ForgeCardTab(Model):
    """One tab of the forge: its slots, the card they drop, and the roll's size."""

    #: The tab, from 1, left to right as the screen draws them.
    tab: Count
    #: The tab's first slot, from 1.
    first_slot: Count
    #: The tab's last slot, from 1.
    last_slot: Count
    #: The card's item id, `CardsC16` or `CardsD16`.
    card: str
    #: The roll is a whole number from 1 to this.
    roll: Count

    class Meta:
        hide = ("first_slot", "last_slot")


class ForgeCardDrop(Model):
    """The game's rule (``facts.world_1.forge.forge_card_drop``).

    Taking ``bars`` finished bars out of a slot at once, more than
    :attr:`more_than_bars`, drops the tab's card when ``multiplier(level) *
    bars ** exponent`` is higher than a whole number rolled from 1 to the
    tab's :attr:`ForgeCardTab.roll`. ``level`` is the Puff Puff Go upgrade's.
    One collection rolls once and drops one card.

    **The multiplier is the upgrade's bonus rounded up**, ``ceil(1 + per_level
    * level / divisor)``: the percentage the forge screen prints is not what
    the roll uses.
    """

    tabs: list[ForgeCardTab]
    #: A collection of this many bars or fewer rolls nothing.
    more_than_bars: Count
    #: The power the bar count is raised to.
    exponent: Numeric
    #: Whether the bonus is rounded up to a whole multiplier before it applies.
    bonus_rounded_up: bool
    #: The bonus's percentage per level of the upgrade.
    bonus_per_level: Numeric
    #: What the percentage is divided by.
    bonus_divisor: Numeric
    #: The upgrade's position in the forge's upgrade list, from 0.
    bonus_upgrade: Count
    #: The upgrade's highest level.
    bonus_max_level: Count

    class Meta:
        match_on = "more_than_bars"

    def multiplier(self, level: int) -> float:
        """What the roll's side is multiplied by at this upgrade level."""
        bonus = 1 + self.bonus_per_level * level / self.bonus_divisor
        return float(math.ceil(bonus)) if self.bonus_rounded_up else bonus

    def chance(self, bars: float, level: int, roll: int) -> float:
        """The chance one collection of ``bars`` drops the card, from 0 to 1.

        The roll ``r`` is drawn from 1 to ``roll`` and the card drops when
        ``r`` is below the product, so ``ceil(product) - 1`` of the ``roll``
        draws drop it.
        """
        if bars <= self.more_than_bars:
            return 0.0
        product = self.multiplier(level) * math.pow(bars, float(self.exponent))
        return min(roll, math.ceil(product) - 1) / roll

    def bars_for_certain(self, level: int, roll: int) -> int:
        """The fewest bars whose collection always drops the card."""
        root = math.pow(roll / self.multiplier(level), 1 / float(self.exponent))
        bars = max(int(self.more_than_bars) + 1, math.floor(root))
        while self.chance(bars, level, roll) < 1:
            bars += 1
        return bars

    def multiplier_steps(self) -> list[tuple[int, int, float]]:
        """``(first level, last level, multiplier)`` for each run of levels sharing one."""
        steps: list[tuple[int, int, float]] = []
        for level in range(self.bonus_max_level + 1):
            value = self.multiplier(level)
            if steps and steps[-1][2] == value:
                steps[-1] = (steps[-1][0], level, value)
            else:
                steps.append((level, level, value))
        return steps

    def render(self) -> str:
        return ", ".join(f"tab {one.tab}: {one.card} 1-{one.roll}" for one in self.tabs)
