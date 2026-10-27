"""A golden food the Beanstalk takes, and what each stack of it adds."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class BeanstalkFood(Model):
    """The food at ``place`` in ``NinjaInfo[29]``, and the bonus each stack adds.

    ``bonuses[t - 1]`` is the game's ``GoldFoodBonuses`` term for stack tier
    ``t`` (``stacks[t - 1]`` food), with no golden food multiplier.
    """

    place: Count
    item: str
    #: The item's golden food text, ``[`` where its amount goes.
    effect: str
    stacks: list[Count]
    bonuses: list[Numeric]

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.item}: " + ", ".join(f"{s}: {b:g}" for s, b in zip(self.stacks, self.bonuses, strict=True))
