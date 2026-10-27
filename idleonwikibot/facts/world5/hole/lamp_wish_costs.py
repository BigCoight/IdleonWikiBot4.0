"""What the Lamp's two curved wishes cost, from ``Holes("LampWishCost")``.

Every wish but two costs ``floor(level * column 2 + column 1)`` of
``LampWishes``; the first and the third follow a curve of the times made::

    0 == t ? 11 > L ? floor(1 + (2 * L + L ** 2)) : 999999
    : 2 == t ? floor(1 + (2 * L + L ** 1.7))

``L`` being ``Holes[21][t]``. The record: ``{"<wish>": {"base": 1, "per": 2,
"power": 2, "below": 11}}``, ``below`` where the wish stops being offered.
"""

from __future__ import annotations

from typing import Any

from pydantic import RootModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model

#: The wish's own count of times made.
LEVEL = "Holes[21][$wish]"


def _record(holes: dict[str, Any]) -> Record:
    return {
        str(holes["first"]): {
            "base": holes["first_base"], "per": holes["first_per"], "power": holes["first_power"],
            "below": holes["below"],
        },
        str(holes["second"]): {
            "base": holes["second_base"], "per": holes["second_per"], "power": holes["second_power"],
        },
    }


class WishCost(Model):
    """One wish's cost: ``base`` and ``per`` raised by ``power``, up to ``below`` wishes."""

    base: float
    per: float
    power: float
    below: int | None = None


class LampWishCostsRecord(RootModel[dict[str, WishCost]]):
    """The ``lamp_wish_costs`` record: each wish's cost, by its place."""


LAMP_WISH_COSTS = Fact(
    name="lamp_wish_costs",
    at=WHOLE_FILE,
    about="what the Lamp's two curved wishes cost by the times they were made",
    read=Pieces(
        anchor=Literal("LampWishCost"),
        pieces=(
            f"$first == $wish ? $below > {LEVEL} ? floor($first_base + ($first_per * {LEVEL}"
            f" + pow({LEVEL}, $first_power))) : $_ : $second == $wish ? floor($second_base"
            f" + ($second_per * {LEVEL} + pow({LEVEL}, $second_power))) : $_",
        ),
        holes={
            "first": Int(0, 100), "below": Int(1, 10_000), "first_base": Number(0, 1e9),
            "first_per": Number(0, 1e9), "first_power": Number(0, 100), "second": Int(0, 100),
            "second_base": Number(0, 1e9), "second_per": Number(0, 1e9), "second_power": Number(0, 100),
            "wish": Code(),
        },
        record=_record,
    ),
    gives=LampWishCostsRecord,
)
