"""Sailing's ship upgrade tables: what each upgrade costs and what it gives.

Neither number is stored in a game table. Both come from branches of the
game's ``_customBlock_Sailing``, ported here and checked against the rules'
own text by the suite (``tests/test_wiki_sailing_ships.py``):

- ``BoatUpgCostType(t, i)`` -- which treasure ship slot ``t`` pays for upgrade
  kind ``i`` (0 loot, 1 speed);
- ``BoatUpgCostQty(t, i)`` -- how much, from the level the ship is at in that
  kind (``Boats[t][3]`` for loot, ``Boats[t][5]`` for speed);
- the base of ``BoatValue`` and ``BoatSpeed`` -- the loot value and speed a
  level gives.

**Every multiplier that reads a save is left out**: the event shop's cost
reduction on the price, and the captain, artifact, sigil, vault and other
bonuses on the values. What is published is the ship on its own.

The cost of upgrade *n* is the cost at level *n - 1*: the price paid to reach
it. Upgrade 0 is where a ship starts and costs nothing, so it has no cost.
"""

from __future__ import annotations

import json
import math
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage

#: How many ships there are. The game creates `Boats` with a loop to 20.
SHIPS = 20

#: How many upgrades the tables show, after upgrade 0.
UPGRADES = 150

#: The upgrade kinds, as `BoatUpgCostType` and `BoatUpgCostQty` number them.
LOOT, SPEED = 0, 1

#: The price below which the game floors a cost. At and above it the cost is
#: left as computed.
FLOORED_BELOW = 1_000_000


def cost_type(ship: int, kind: int) -> int:
    """The treasure ship slot ``ship`` (from 0) pays in for one upgrade kind."""
    if kind == LOOT:
        return 0 if ship < 4 else min(30, 1 + 2 * (ship - 4))
    if ship < 2:
        return ship
    if ship < 5:
        return 1 + 2 * (ship - 2)
    return min(30, 2 * (ship - 4))


def upgrade_cost(ship: int, kind: int, level: int) -> float:
    """The game's price for the next upgrade from ``level``, before discounts.

    Three curves, chosen by the treasure paid in: type 0, the odd types, and
    the even types above 0.
    """
    paid_in = cost_type(ship, kind)
    if paid_in == 0:
        value = (5 + 4 * level) * (1.17 - 0.12 * level / (level + 200)) ** level
    elif paid_in % 2 == 1:
        value = (5 + 2 * level) * (1.15 - 0.1 * level / (level + 200)) ** level
    else:
        value = (2 + level) * (1.12 - 0.07 * level / (level + 200)) ** level
    return math.floor(value) if value < FLOORED_BELOW else value


def published_cost(value: float) -> int:
    """A price as published: the game's floor below 1e6, the nearest whole above.

    The fraction the game keeps above 1e6 never shows: the page draws three
    significant figures and a whole-number tooltip.
    """
    return int(value) if value < FLOORED_BELOW else math.floor(value + 0.5)


def loot_value(level: int) -> int:
    """The loot value a ship's loot level gives, before bonuses."""
    return 5 + (2 + (level // 8) ** 2) * level


def speed_value(level: int) -> int:
    """The speed a ship's speed level gives, before bonuses."""
    return 10 + (5 + (level // 7) ** 2) * level


def upgrade_table(kind: int) -> dict[str, Any]:
    """One kind's table: the treasure each ship pays in, and a row per upgrade.

    A row's ``costs`` holds one price per ship slot, in slot order; upgrade 0's
    is None, since a ship starts there.
    """
    value = loot_value if kind == LOOT else speed_value
    rows: list[dict[str, Any]] = [{"upgrade": 0, "costs": None, "value": value(0)}]
    for upgrade in range(1, UPGRADES + 1):
        costs = [published_cost(upgrade_cost(ship, kind, upgrade - 1)) for ship in range(SHIPS)]
        rows.append({"upgrade": upgrade, "costs": costs, "value": value(upgrade)})
    return {"costTypes": [cost_type(ship, kind) for ship in range(SHIPS)], "rows": rows}


def sailing_ships_data(source: Source, version: str) -> DataPage:
    """The loot and speed upgrade tables for every ship slot.

    ``source`` is not read: nothing here is in a game table. It is taken so
    every data page is built the same way, and the build still labels the page.
    """
    del source
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "ships": SHIPS,
            "upgrades": UPGRADES,
        },
        "loot": upgrade_table(LOOT),
        "speed": upgrade_table(SPEED),
    }
    return DataPage(
        title="Module:SailingShips/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="SailingShips-data.json",
    )
