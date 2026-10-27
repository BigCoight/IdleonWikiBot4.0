"""A bonus the Arcade Shop sells, with what the game's rules make of it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.text_marks import Unit
from idleonwikibot.models._core.types import Count, Numeric


class ArcadeShopBonus(Model):
    """One bonus of the gold ball shop.

    ``max_level`` is the last level paid in gold balls (the first the cost rule prices on its
    own, as the next level's price is read at the level below it) and ``max_bonus`` the curve
    there; ``top_level`` is the shop's top, past the flat steps, and ``top_bonus`` the most the
    bonus reaches: ``max_bonus`` times what ``ArcadeBonus`` multiplies it by at the top, every
    companion the rule reads owned. ``cost_to_max`` sums ``ArcadeCost`` over the gold ball
    levels; ``cost_to_max_reduced`` is the same with the Gold Ball Stamp past its floor.
    """

    #: The bonus's place in the shop, from 1: what the wiki numbers its pictures by.
    order: Count
    #: The game's whole sentence, its mark left for the page to fill.
    effect: str
    #: What the bonus does: the sentence without its mark.
    bonus: str
    unit: Unit
    curve: LevelCurve | None
    max_level: Count
    top_level: Count
    max_bonus: Numeric | None
    top_bonus: Numeric | None
    cost_to_max: Numeric
    cost_to_max_reduced: Numeric

    class Meta:
        match_on = "order"

    def render(self) -> str:
        return f"{self.order}: {self.bonus} ({self.unit}), {self.cost_to_max:g} balls to {self.max_level}"
