"""What the Lamp's two curved wishes cost, from ``Holes("LampWishCost")``.

Every wish but two costs ``floor(level * column 2 + column 1)`` of
``LampWishes``; the first and the third follow a curve of the times made::

    0 == t ? 11 > L ? floor(1 + (2 * L + L ** 2)) : 999999
    : 2 == t ? floor(1 + (2 * L + L ** 1.7))

``L`` being ``Holes[21][t]``. The record: ``{"<wish>": {"base": 1, "per": 2,
"power": 2, "below": 11}}``, ``below`` where the wish stops being offered.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record

LEVEL = r'\w+\.asNumber\(\w+\.engine\.getGameAttribute\("Holes"\)\[21\]\[0\|t\]\)'
CURVE = rf"Math\.floor\(([\d.]+)\+\(([\d.]+)\*{LEVEL}\+Math\.pow\({LEVEL},([\d.]+)\)\)\)"
COSTS = re.compile(rf'"LampWishCost"==e\)return (\d+)==t\?(\d+)>{LEVEL}\?{CURVE}:\d+:(\d+)==t\?{CURVE}')


def _read(code: str) -> Record:
    found = list(COSTS.finditer(code))
    if len(found) != 1:
        raise FactNotFound(f"the Lamp's wish costs: {len(found)} matches of the known shape")
    g = found[0].groups()
    return {
        g[0]: {"base": float(g[2]), "per": float(g[3]), "power": float(g[4]), "below": int(g[1])},
        g[5]: {"base": float(g[6]), "per": float(g[7]), "power": float(g[8])},
    }


def read_lamp_wish_costs(root: Node, source: bytes) -> Record:
    """``{wish: {"base", "per", "power", "below"?}}`` for the wishes whose cost is a curve.

    Raises:
        FactNotFound: If the cost rule is not in the shape above.
    """
    return _read(text_of(root, source))


LAMP_WISH_COSTS = Fact(
    name="lamp_wish_costs",
    block=None,
    about="what the Lamp's two curved wishes cost by the times they were made",
    read=read_lamp_wish_costs,
)
