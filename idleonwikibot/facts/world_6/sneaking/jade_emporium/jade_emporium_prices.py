"""What each place in the Jade Emporium costs, from the game's own formula.

The price is in no data section. The Emporium screen charges, and draws, the
``EmporiumCost`` branch of ``_customBlock_Ninja`` for the place an upgrade
sits at in the Emporium's order (``NinjaInfo[24]``)::

    if("EmporiumCost"==e)return(300+500*t+Math.pow(t,3))*Math.pow(2.52,t)
        *Math.pow(3.07,Math.max(0,t-28))*Math.pow(160,Math.max(0,t-38));

so the price belongs to the place, not to the upgrade. The branch is run for
every place the ``AvailableEmporiumPurchases`` branch counts.
"""

from __future__ import annotations

import math
from collections.abc import Callable

from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.run import BranchOf, Count, Outcome, Run
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The dispatch function, its price branch, and the branch counting the places.
BLOCK, PRICE, PLACES = "Ninja", "EmporiumCost", "AvailableEmporiumPurchases"

#: The only calls a price may make.
MATH: dict[str, Callable[..., Json]] = {
    "pow": math.pow,
    "max": max,
    "min": min,
    "round": round,
    "floor": math.floor,
    "ceil": math.ceil,
}


def _prices(outcomes: list[Outcome]) -> Record:
    """``{"prices": [...]}``, the price of every place from 0.

    Raises:
        FactNotFound: If a place's price is not a number.
    """
    return {"prices": [_number(one.value) for one in outcomes]}


def _number(value: Json) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise FactNotFound(f"{PRICE} gives {value!r}, not a number")
    return float(value)


class JadeEmporiumPricesRecord(Model):
    """The ``jade_emporium_prices`` record."""

    prices: list[float]


JADE_EMPORIUM_PRICES = Fact(
    name="jade_emporium_prices",
    at=Block(BLOCK),
    about="the Jade Coins each place in the Jade Emporium costs",
    read=Run(BranchOf(PRICE), inputs=(Count(BranchOf(PLACES)),), calls=MATH, record=_prices),
    gives=JadeEmporiumPricesRecord,
    place=Place("Sneaking", "Jade Emporium"),
)
