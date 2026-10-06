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

import re

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.rules import Rules
from idleonwikibot.facts.world7.table_rules import function_body, sub_expression

LIST = re.compile(r'\.NinjaInfo\[(\d+)\]\.length/(\d+)\)')
ITEM = re.compile(r'\.NinjaInfo\[(\d+)\]\[(\d+)\+(\d+)\*\w+\]')
PLACE = re.compile(r'getGameAttribute\("Ninja"\)\[104\]\[(\w+)\]')
#: A stack's size in the term: ``1e3 * Math.pow(10, tier)``.
STACK = "1+1e3*Math.pow(10,"


def read_beanstalk_bonus(root: Node, source: bytes) -> Record:
    """``{"block", "rules": {"Beanstalk": ...}, "list", "stride", "offset"}``.

    The same term over ``EquipmentQuantity`` is a golden food held in a slot;
    the stalk's reads ``Ninja[104]``.

    Raises:
        FactNotFound: If the term or the list is not read one way.
    """
    body = function_body(root, source, "GoldFoodBonuses")
    text = source[body.start_byte:body.end_byte].decode("utf-8", "replace")
    lists, items = set(LIST.findall(text)), set(ITEM.findall(text))
    if len(lists) != 1 or len(items) != 1:
        raise FactNotFound(f"the Beanstalk's food list is read {len(lists)} and {len(items)} ways, not one")
    (index, stride), (index2, offset, stride2) = lists.pop(), items.pop()
    if (index, stride) != (index2, stride2):
        raise FactNotFound(f"the Beanstalk's list is NinjaInfo[{index}] by {stride} and NinjaInfo[{index2}] by {stride2}")
    term = sub_expression(body, source, "the Beanstalk's bonus",
                          "^c[.]asNumber[(]a[.]engine[.]getGameAttribute[(].DNSM.[)][.]h[.]GfoodMap[.]h[.]Amount[)].*Ninja.*2[.]14",
                          kind="binary_expression")
    places = set(PLACE.findall(term))
    if len(places) != 1 or STACK not in term:
        raise FactNotFound("the Beanstalk's bonus does not read one place's stack as 1e3 * 10^tier")
    return {
        "block": "GoldFoodBonuses",
        "rules": {"Beanstalk": {"inputs": [places.pop()], "statements": [], "expression": term}},
        "list": int(index), "stride": int(stride), "offset": int(offset),
    }


class BeanstalkBonusRulesRecord(Rules):
    """The ``beanstalk_bonus`` record: its rules, and what it holds beside them."""

    list_: int = Field(alias='list')
    stride: int
    offset: int


BEANSTALK_BONUS = Fact(
    name="beanstalk_bonus",
    at=WHOLE_FILE,
    about="the golden foods the Beanstalk takes and what a stack of one adds",
    read=read_beanstalk_bonus,
    gives=BeanstalkBonusRulesRecord,
)
