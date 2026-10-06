"""How a Jewel Cog's tier and boost are rolled, from the cog reward handler.

A Jewel Cog starts as the first tier and climbs while a draw falls under
``climbChance``, at most ``climbs`` times::

    for (DummyText = "CogCry0", e = 0; 5 > e;) {
        var s = e++;
        if (!(.35 > random())) break;
        DummyText = "CogCry" + (s + 1);
        ... delete the cog's boost (e, f) and area (h) ...
        .25 > random() ? h = "row" : .334 > random() && (h = "column");
        h set && (.5 > random() ? e = round(randomInt(30, 40) + 23 * (s + 1))
                                : f = round(randomInt(30, 40) + 23 * (s + 1)))
    }

so each climb rolls the cog's boost area afresh -- a row at ``rowChance``,
otherwise a column at ``columnChance`` -- and, with an area, its boost of
``boostLow`` to ``boostHigh`` plus ``boostStep`` per tier. The tiers are named
by the game's prefix list (``"Topaz_ Ruby_ ..."``), read where it names a cog.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

NUMBER = r"\d*\.?\d+"
ROLL = re.compile(
    rf'this\._DummyText="CogCry0",\w+=0;(\d+)>\w+;\)\{{var \w+=\w+\+\+;if\(!\(({NUMBER})>\w+\.randomFloat\(\)\)\)break;'
    rf'.{{0,1200}}?({NUMBER})>\w+\.randomFloat\(\)\?[^?]{{0,120}}\.h\.h="row":({NUMBER})>\w+\.randomFloat\(\)&&'
    rf'[^;]{{0,400}}?Math\.round\(\w+\.randomInt\((\d+),(\d+)\)\+(\d+)\*\(\w+\+1\)\)',
    re.S,
)
NAMES = re.compile(r'"([A-Za-z_ ]+)"\.split\(" "\)\[0\|\w+\.asNumber\(\w+\.replace\(\w+,"CogCry",""\)\)\]')


def read_jewel_cog_roll(root: Node, source: bytes) -> Record:
    """``{"climbs", "climbChance", "rowChance", "columnChance", "boostLow", "boostHigh", "boostStep", "names"}``.

    Raises:
        FactNotFound: If the roll or the names are not found once.
    """
    text = source.decode("utf-8", "replace")
    found = set(ROLL.findall(text))
    if len(found) != 1:
        raise FactNotFound(f"the Jewel Cog roll is written {len(found)} ways, not one")
    names = set(NAMES.findall(text))
    if len(names) != 1:
        raise FactNotFound(f"the Jewel Cog names are written {len(names)} ways, not one")
    climbs, chance, row, column, low, high, step = found.pop()
    return {
        "climbs": int(climbs), "climbChance": float(chance), "rowChance": float(row), "columnChance": float(column),
        "boostLow": int(low), "boostHigh": int(high), "boostStep": int(step),
        "names": [one.replace("_", " ").strip() for one in names.pop().split(" ")],
    }


class JewelCogRollRecord(Model):
    """The ``jewel_cog_roll`` record."""

    climbs: int
    climb_chance: float
    row_chance: float
    column_chance: float
    boost_low: int
    boost_high: int
    boost_step: int
    names: list[str]


JEWEL_COG_ROLL = Fact(
    name="jewel_cog_roll",
    at=WHOLE_FILE,
    about="how a Jewel Cog's tier and boost are rolled, and its tiers' names",
    read=read_jewel_cog_roll,
    gives=JewelCogRollRecord,
)
