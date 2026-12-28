"""One of the Coral Kid's upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText
from idleonwikibot.models.world_7.coral_reef.coral_rules import KidBonus


class CoralKidUpgrade(Model, WordsInDescription, KeyedByIndex):
    """An upgrade's text, from entry 25 of the composite ``Spelunky`` list, and
    the numbers the game's code holds for it.

    The text is the game's data; the cost growth, the bonus curve and the total
    Divinity level that unlocks the upgrade are constants of its code, read by
    `CoralRulesFacts` one list per kind in upgrade order and joined here by
    position. They are `None` on a build extracted before that code fact
    existed. The cost's base (`kidBase * kidPositionGrowth ** index`) stays in
    `CoralRulesFacts`: it is one rule for every upgrade.
    """

    #: The position in ``Spelunky[25]``, from 0.
    index: Count
    description: DisplayText
    #: What the cost is multiplied by per level: `CoralRules.kid_level_growth`.
    cost_growth: float | None = None
    #: What a level gives: `CoralRules.kid_bonuses`.
    bonus: KidBonus | None = None
    #: The total Divinity level that unlocks it: `CoralRules.kid_unlock_levels`.
    unlock_level: float | None = None

    class Meta:
        match_on = "index"
        hide = ("index",)
        costs = (Cost(
            formula="ifless({index}, 6, 10000000 * pow(6, {index}), "
                    "pow(ifless({index}, 10, 7, 5) + 2 * ({index} - 6), {index} - 6)) * pow({cost_growth}, L)",
        ),)

    def render(self) -> str:
        return str(self.description)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """An upgrade's bonus curve."""
        return BonusFace(text=text, curve=counted(self.bonus.bonus_curve if self.bonus else None))
