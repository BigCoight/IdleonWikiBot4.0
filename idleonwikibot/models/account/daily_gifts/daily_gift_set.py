"""A Daily Gifts set: what its gift box can hold and the four bonuses its plushies raise."""

from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BeforeValidator

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, Numeric

#: How a set's bonus total is applied, as the set's own cell names it after `|`: `pct` adds the
#: total as a percent, `multi` multiplies by 1 + total/100, `base` adds the total itself.
BonusKind = Literal["pct", "multi", "base"]


class GiftSetBonus(Model):
    """One of a set's four bonuses: the stat, and how its total is applied."""

    stat: DisplayText
    kind: BonusKind


def _stat_and_kind(cell: object) -> object:
    """``"Mining_Efficiency|pct"`` as its stat and kind; anything else is left for validation to refuse."""
    if not isinstance(cell, str) or "|" not in cell:
        return cell
    stat, kind = cell.split("|")
    return {"stat": stat, "kind": kind}


SetBonus = Annotated[GiftSetBonus, BeforeValidator(_stat_and_kind)]


class DailyGiftSet(Model):
    """One row of `GiftsSets`: a skill's gift set.

    Columns 0 to 8 are what a reward draw picks from: `RewardType` walks `RewardOdds`' nine odds
    and returns the column whose odds the roll falls in, so each column's odds are the odds of the
    same position. A `PlushieN` reward is the plushie at position N of `GiftsPlushies`; `Misc`
    is gems or arcade balls, half each.
    """

    set: Count
    #: The rarest reward: `RewardOdds` adds the odds of gear already owned to this one.
    top_plushie: DisplayText = column(0)
    #: The nametag reward; its odds move to column 0 once the nametag reaches level 5.
    nametag: DisplayText = column(1)
    #: The cape reward; its odds move to column 0 once the cape is owned.
    cape: DisplayText = column(2)
    #: The hat reward; its odds move to column 0 once the hat is owned.
    hat: DisplayText = column(3)
    plushie_3: DisplayText = column(4)
    plushie_2: DisplayText = column(5)
    plushie_1: DisplayText = column(6)
    plushie_0: DisplayText = column(7)
    #: `Misc`: the opening screen gives gems or arcade balls, half each.
    misc: DisplayText = column(8)
    #: The four bonuses, `BonusQtyTOTAL(set, 0..3)`.
    bonus_0: SetBonus = column(9)
    bonus_1: SetBonus = column(10)
    bonus_2: SetBonus = column(11)
    bonus_3: SetBonus = column(12)
    #: `BonusQtyColour` colours bonus N's total by this column (13 + N): below it, below 5x, 100x,
    #: 1000x and 10000x it.
    colour_step_0: Numeric = column(13)
    colour_step_1: Numeric = column(14)
    colour_step_2: Numeric = column(15)
    colour_step_3: Numeric = column(16)

    class Meta:
        match_on = "set"

    def render(self) -> str:
        return f"set {self.set}: {self.bonus_0.stat}"

    def rewards(self) -> list[str]:
        """Columns 0 to 8 in order: the reward `RewardType` returns for each place of `RewardOdds`."""
        return [self.top_plushie, self.nametag, self.cape, self.hat, self.plushie_3, self.plushie_2,
                self.plushie_1, self.plushie_0, self.misc]
