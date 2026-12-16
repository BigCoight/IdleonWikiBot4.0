"""What a gift box's ``Misc`` reward gives, from the code that opens the box.

A reward that is neither a plushie nor gear is gems or arcade balls, a draw each::

    .5 > randomFloat()
        ? (reward = "PremiumGem," + max(10, min(5000, round(10 / pow(1 - randomFloat(), .604)))), ...)
        : (reward = "ArcBall," + max(1, min(1000, round(10 / pow(1 - randomFloat(), .3)))),
           OptionsListAccount[74] = round(OptionsListAccount[74] + ...))

The record holds the chance of the first, and each with the fewest and most it gives; the second is
the game's name for a count no item holds, so the record also names the counter it adds to.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, Int, Number, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.currency import Currency
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.account.daily_gifts.daily_gift_rows import DailyGiftMiscDraw
from idleonwikibot.repos._core.places import Place


class DailyGiftMiscReward(Model):
    """The ``daily_gift_misc_reward`` record: ``first`` with chance ``chance``, else ``second``."""

    chance: float
    first: ItemId
    first_least: int
    first_most: int
    #: The game's name for the second, which no item holds; ``second_counter`` is its ``OptionsListAccount`` counter.
    second: str
    second_least: int
    second_most: int
    second_counter: int

    def drawn(self, second: Currency, name: str) -> DailyGiftMiscDraw:
        """The reward's two outcomes, ``second`` the currency its counter names, ``name`` both outcomes'."""
        return DailyGiftMiscDraw(name=name, chance=self.chance, first=Currency(item=self.first), first_least=self.first_least,
                                 first_most=self.first_most, second=second, second_least=self.second_least,
                                 second_most=self.second_most)


def _drawn(item: str, then: str) -> str:
    return (f'(this._GenINFO[25][$_] = ${item} + max(${item}Least, min(${item}Most, round($_ / pow(1 - random.randomFloat(), $_)))),'
            f" {then})")


DAILY_GIFT_MISC_REWARD = Fact(
    name="daily_gift_misc_reward",
    at=WHOLE_FILE,
    about="what a gift box's Misc reward gives",
    read=Pieces(
        anchor=Literal("PremiumGem,"),
        pieces=(f"$chance > random.randomFloat() ? {_drawn('first', '$$$')}"
                f" : {_drawn('second', 'OptionsListAccount[$secondCounter] = $_')}",),
        holes={"chance": Chance(), "first": Text(suffix=","), "firstLeast": Int(), "firstMost": Number(),
               "second": Text(suffix=","), "secondLeast": Int(), "secondMost": Number(), "secondCounter": Int()},
    ),
    gives=DailyGiftMiscReward,
    place=Place("Daily Gifts"),
)
