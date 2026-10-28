"""Which golden foods the Beanstalk takes, and what a stack of one adds.

``GoldFoodBonuses`` walks ``CustomLists.NinjaInfo[29]`` ``stride`` entries at a
time, the food's item at ``offset``; for a food on the stalk (``Ninja[104][i]``
above 0) it adds to the bonus::

    Amount * GfoodBonusMULTI * .05 * getLOG(1 + 1e3 * Math.pow(10, tier))
        * (1 + getLOG(1 + 1e3 * Math.pow(10, tier)) / 2.14)

with ``tier`` the stack the stalk holds, ``Ninja[104][i]``, and ``i`` the food's
place in the list. The record holds that term as a rule, its input the place,
and where the list is.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.facts import (
    Block,
    Fact,
    Record,
    exactly_one,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.holes import Code, Int, Raw
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.repos._core.places import Place

#: The Beanstalk's food list in ``NinjaInfo``, read in strides.
FOOD = "CustomLists.h.NinjaInfo[$list]"


def _record(holes: dict[str, Json]) -> Record:
    """The rule is the bonus added that reads a place's stack.

    Raises:
        FactNotFound: If not exactly one bonus reads a place's stack.
    """
    terms = [one for one in (dug(each, str) for each in entries(holes, "bonus")) if "Ninja" in one and "1e3*Math.pow(10," in one]
    exactly_one(terms, "the golden-food bonus reading the Beanstalk's stack")
    return {
        "block": "GoldFoodBonuses",
        "rules": {"Beanstalk": {"inputs": [holes["place"]], "statements": [], "expression": terms[0]}},
        "list": holes["list"], "stride": holes["stride"], "offset": holes["offset"],
    }


class BeanstalkBonusRulesRecord(Rules):
    """The ``beanstalk_bonus`` record: its rules, and what it holds beside them."""

    list_: int = Field(alias='list')
    stride: int
    offset: int


BEANSTALK_BONUS = Fact(
    name="beanstalk_bonus",
    at=Block("GoldFoodBonuses"),
    about="the golden foods the Beanstalk takes and what a stack of one adds",
    read=Pieces(
        pieces=(
            Same(f"floor({FOOD}.length / $stride)"),
            Same(f"{FOOD}[$offset + $stride * $_]"),
            Each("DNSM.h.GfoodBonus = DNSM.h.GfoodBonus + $bonus"),
            "getLOG(1 + 1000 * pow(10, Ninja[104][$place])) / 2.14",
        ),
        holes={"list": Int(), "stride": Int(), "offset": Int(), "bonus": Raw(), "place": Code()},
        record=_record,
    ),
    gives=BeanstalkBonusRulesRecord,
    place=Place("Sneaking"),
)
