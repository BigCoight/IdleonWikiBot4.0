"""Which Summoning upgrades the board draws as a discount, as its screen fills them.

    49==U||57==U||72==U ? replace("}", Math.round(1e4*(1 - 1/(1 + SummUpgBonus(U)/100)))/100) : ...

so the upgrades at ``discounts`` show ``}`` as ``1 - 1/(1 + bonus/100)``.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Cases
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model


def _record(values: dict[str, Any]) -> Record:
    """``{"discounts"}``, in order."""
    return {"discounts": sorted(values["discounts"])}


class SummoningDiscountsRecord(Model):
    """The ``summoning_discounts`` record."""

    discounts: list[int]


SUMMONING_DISCOUNTS = Fact(
    name="summoning_discounts",
    at=WHOLE_FILE,
    about="which Summoning upgrades draw their bonus as a discount",
    read=Pieces(
        (
            '$discounts ? this._DT1 = engine.replace(this._DT1, "}", "" + round((1 - 1 / (Summoning("SummUpgBonus",'
            ' $_, 0) / 100 + 1)) * 10000) / 100) : $_',
        ),
        holes={"discounts": Cases()},
        anchor=Literal("SummUpgBonus"),
        record=_record,
    ),
    gives=SummoningDiscountsRecord,
)
