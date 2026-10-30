"""A bonus of the gold ball shop as the shop shows it, and its earlier wordings."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.earlier_value import EarlierValue
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.text_marks import Unit, reworded
from idleonwikibot.models._core.types import Count, Numeric


class ArcadeRewording(Model):
    """A bonus as an earlier build worded it, through the last rotation that showed it: its whole
    sentence, and what it did and its unit where those changed."""

    through: Count
    effect: str
    bonus: str | None = None
    unit: Unit | None = None

    @classmethod
    def of(cls, earlier: EarlierValue) -> ArcadeRewording:
        """The rewording one earlier value of a bonus's ``effect`` records."""
        changed = reworded(str(earlier.before), str(earlier.after))
        return cls(through=earlier.through, effect=str(earlier.before), bonus=changed.said, unit=changed.unit)

    def render(self) -> str:
        return f"through {self.through}: {self.effect}"


class ArcadeShopBonus(Model):
    """One bonus of the gold ball shop.

    ``max_level`` is the last level paid in gold balls (the first level ``ArcadeCost`` prices on its
    own, as the next level's price is read at the level below it); ``top_level`` is the shop's top,
    past the flat steps.
    """

    #: The bonus's row in ``ArcadeShopInfo``: the argument ``ArcadeCost`` takes.
    index: Count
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
    #: The bonus's earlier wordings, each through the last rotation that showed it.
    history: list[ArcadeRewording] = []

    class Meta:
        hide = ("index", "order")
        match_on = "order"

    def render(self) -> str:
        return f"{self.order}: {self.bonus} ({self.unit}) to {self.max_level}"


class ArcadeShopRow(ArcadeShopBonus):
    """A bonus with its price by level (``ArcadeCost``), its gold balls to max without the Gold Ball
    Stamp and with it, and the bonus at its last gold ball level and at the shop's top (``ArcadeBonus``)."""

    cost: RulePrice | None = None
    cost_to_max: Numeric | None = None
    cost_to_max_reduced: Numeric | None = None
    max_bonus: Numeric | None = None
    top_bonus: Numeric | None = None
