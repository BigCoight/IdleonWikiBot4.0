"""Which Summoning upgrades the board draws as a discount, as its screen fills them.

    49==U||57==U||72==U ? replace("}", Math.round(1e4*(1 - 1/(1 + SummUpgBonus(U)/100)))/100) : ...

so the upgrades at ``discounts`` show ``}`` as ``1 - 1/(1 + bonus/100)``.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

U = r"this\._GenINFO\[136\]"


def read_summoning_discounts(root: Node, source: bytes) -> Record:
    """``{"discounts"}``.

    Raises:
        FactNotFound: If no single test chooses the discount fill.
    """
    found = set(re.findall(
        r"((?:\d+==" + U + r"\|\|)*\d+==" + U + r")\?this\._DT1=y\.replace\(this\._DT1,\"\}\",\"\"\+Math\.round\(1e4\*"
        r'\(1-1/\(1\+m\._customBlock_Summoning\("SummUpgBonus"',
        text_of(root, source),
    ))
    if len(found) != 1:
        raise FactNotFound(f"Summoning discounts: {len(found)} tests of the known shape")
    return {"discounts": sorted(int(one) for one in re.findall(r"(\d+)==", found.pop()))}


class SummoningDiscountsRecord(Model):
    """The ``summoning_discounts`` record."""

    discounts: list[int]


SUMMONING_DISCOUNTS = Fact(
    name="summoning_discounts",
    at=WHOLE_FILE,
    about="which Summoning upgrades draw their bonus as a discount",
    read=read_summoning_discounts,
    gives=SummoningDiscountsRecord,
)
