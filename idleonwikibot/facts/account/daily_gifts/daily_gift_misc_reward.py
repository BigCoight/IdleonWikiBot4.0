"""What a gift box's ``Misc`` reward gives, from the code that opens the box.

A reward that is neither a plushie nor gear is gems or arcade balls, a draw each::

    .5 > randomFloat()
        ? (reward = "PremiumGem," + max(10, min(5000, round(10 / pow(1 - randomFloat(), .604)))), ...)
        : (reward = "ArcBall," + max(1, min(1000, round(10 / pow(1 - randomFloat(), .3)))), ...)

The record holds the chance of the first, and each item with the fewest and most it gives.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, Int, Number, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.repos._core.places import Place


class DailyGiftMiscReward(Model):
    """The ``daily_gift_misc_reward`` record: ``first`` with chance ``chance``, else ``second``."""

    chance: float
    first: ItemId
    first_least: int
    first_most: int
    second: ItemId
    second_least: int
    second_most: int


def _drawn(item: str) -> str:
    return (f'(this._GenINFO[25][$_] = ${item} + max(${item}Least, min(${item}Most, round($_ / pow(1 - random.randomFloat(), $_)))),'
            " $$$)")


DAILY_GIFT_MISC_REWARD = Fact(
    name="daily_gift_misc_reward",
    at=WHOLE_FILE,
    about="what a gift box's Misc reward gives",
    read=Pieces(
        anchor=Literal("PremiumGem,"),
        pieces=(f"$chance > random.randomFloat() ? {_drawn('first')} : {_drawn('second')}",),
        holes={"chance": Chance(), "first": Text(suffix=","), "firstLeast": Int(), "firstMost": Number(),
               "second": Text(suffix=","), "secondLeast": Int(), "secondMost": Number()},
    ),
    gives=DailyGiftMiscReward,
    place=Place("Daily Gifts"),
)
