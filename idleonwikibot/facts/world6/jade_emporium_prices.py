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
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import branch_value, literal, text_of
from idleonwikibot.core.extract.errors import UnknownIdentifier, UnsupportedConstruct
from idleonwikibot.core.extract.evaluate import Evaluator
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The dispatch function, its price branch, and the branch counting the places.
BLOCK, PRICE, PLACES = "Ninja", "EmporiumCost", "AvailableEmporiumPurchases"

#: The only calls a price may make.
MATH: dict[str, Callable[..., Any]] = {
    "pow": math.pow,
    "max": max,
    "min": min,
    "round": round,
    "floor": math.floor,
    "ceil": math.ceil,
}


def read_emporium_prices(body: Node, source: bytes) -> Record:
    """The price of every place, from 0.

    Raises:
        FactNotFound: If either branch is missing, the count is not a literal, or
            the price uses anything but its place and ``Math``.
    """
    function = body.parent
    parameters = (
        function.child_by_field_name("parameters") if function is not None else None
    )
    names = (
        [text_of(one, source) for one in parameters.named_children]
        if parameters is not None
        else []
    )
    if len(names) < 2:
        raise FactNotFound(f"_customBlock_{BLOCK} takes {names}, not a key and a place")
    places = literal(branch_value(body, source, PLACES), source)
    if not isinstance(places, int):
        raise FactNotFound(f"{PLACES} returns {places!r}, not a count")
    price = branch_value(body, source, PRICE)
    prices: list[float] = []
    for place in range(places):
        try:
            value = Evaluator(
                scope={names[1]: place, "Math": {}}, collectors=dict(MATH)
            ).evaluate(price)
        except (
            UnsupportedConstruct,
            UnknownIdentifier,
            KeyError,
            IndexError,
            TypeError,
        ) as error:
            raise FactNotFound(
                f"{PRICE} does not run for place {place}: {error}"
            ) from error
        prices.append(_number(value))
    return {"prices": prices}


def _number(value: Any) -> float:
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
    read=read_emporium_prices,
    gives=JadeEmporiumPricesRecord,
)
