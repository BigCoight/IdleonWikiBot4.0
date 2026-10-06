"""``Module:SailingShips/data.json``: Sailing's islands, artifacts, captains and ships.

``slots`` (`SailingSlotCostFacts`) gives each captain and ship slot's cost,
``frames`` (`SailingShipFrameFacts`) the ship level each frame is drawn from and
whether it waits on a grid square, and ``chests`` (`SailingChestTierFacts`) each
chest tier's base chance, from the game's ``NewCaptBoatSlot``, ``BoatFrame`` and
``AddChest``.

The islands, artifacts and captain bonuses are read from their repositories
(`SailingIslandRepo`, `SailingArtifactRepo`, `SailingCaptainBonusRepo`); where an artifact sits
and what a captain can roll follow the game's own rules, below.

The ship upgrade tables: what each upgrade costs and what it gives.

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
from idleonwikibot.repos.world5.sailing_artifact_repo import SailingArtifactRepo
from idleonwikibot.repos.world5.sailing_captain_bonus_repo import SailingCaptainBonusRepo
from idleonwikibot.repos.world5.sailing_chest_tier_facts import SailingChestTierFacts
from idleonwikibot.repos.world5.sailing_island_repo import SailingIslandRepo
from idleonwikibot.repos.world5.sailing_ship_frame_facts import SailingShipFrameFacts
from idleonwikibot.repos.world5.sailing_slot_cost_facts import SailingSlotCostFacts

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


#: The Edge's position among the islands, and how many artifacts it holds once
#: the Jade Emporium's Brighter Lighthouse Bulb is owned: the game sets
#: `IslandInfobox[14][2]` to 4 when `EmporiumBonus` 34 is 1.
THE_EDGE, THE_EDGE_WITH_BULB = 14, 4

#: The five forms an artifact takes after its base, in the order the game lists them.
FORMS = ("ancient", "eldritch", "sovereign", "omnipotent", "transcendent")

#: The captain tiers the game rolls for, and its roll's constants
#: (`CaptainPedastalBonusQTYGen`).
CAPTAIN_TIERS = 7
CAPTAIN_SCALE, TIER_BASE, TIER_STEP, TOP_TIER_FLOOR = 0.15, 0.5, 0.8, 0.65


def islands(source: Source) -> list[dict[str, Any]]:
    """Every island in the game's order, with its treasures and its artifacts.

    Island *i* (from 0) pays treasures ``2i+1`` and ``2i+2``: the chest draws
    ``SailT(1+2*island)``, and `TreasureGoldBarConvert` pairs treasure *t* with
    island ``floor(t/2)``. Its artifacts are the next ``count`` rows of
    `SailingArtifactRepo` after every earlier island's, as every Sailing screen counts
    them, with The Edge's count as the Brighter Lighthouse Bulb raises it.
    """
    names = [name for name, _ in source.repo(SailingArtifactRepo).items()]
    out: list[dict[str, Any]] = []
    at = 0
    for index, (name, island) in enumerate(source.repo(SailingIslandRepo).items()):
        count = THE_EDGE_WITH_BULB if index == THE_EDGE else int(island.artifacts)
        out.append(
            {
                "index": index,
                "name": name,
                "distance": island.distance,
                "cloudUnlock": island.unlock_quantity,
                "captainExp": island.exp_per_trip,
                "treasures": [2 * index + 1, 2 * index + 2],
                "artifacts": names[at : at + count],
            }
        )
        at += count
    return out


def artifacts(source: Source) -> list[dict[str, Any]]:
    """Every artifact: its text, the amount its ``{`` stands for, and each form's text.

    The amount is `ArtifactInfo`'s column 3 (``qty_bonus``), which the live
    table writes in place of ``{`` on every artifact that has one.
    """
    out: list[dict[str, Any]] = []
    for name, one in source.repo(SailingArtifactRepo).items():
        forms = [str(getattr(one, f"{form}_bonus") or "") for form in FORMS]
        out.append(
            {
                "name": name,
                "bonusQty": one.qty_bonus,
                "bonus": str(one.bonus),
                "forms": forms,
            }
        )
    return out


def captain_effect(value: float) -> int:
    """A rolled amount as the game keeps it: `floor(0.15 * roll)`."""
    return math.floor(CAPTAIN_SCALE * value)


def captains(source: Source) -> list[dict[str, Any]]:
    """Each captain bonus, the least it can roll, and the most per tier.

    Tiers 0 to 5 roll between the bonus's minimum and
    ``trunc((0.5 + 0.8*tier) * max)``; tier 6 rolls from
    ``trunc(5.3 * max * 0.65)`` to ``trunc(5.3 * max)``. Both ends are then
    kept as ``floor(0.15 * roll)``.
    """
    out: list[dict[str, Any]] = []
    for key, one in source.repo(SailingCaptainBonusRepo).items():
        tops = [math.trunc((TIER_BASE + TIER_STEP * tier) * one.max) for tier in range(CAPTAIN_TIERS)]
        top_tier_floor = math.trunc(tops[-1] * TOP_TIER_FLOOR)
        out.append(
            {
                "index": int(key),
                "bonus": str(one.bonus),
                "least": captain_effect(one.min),
                "leastTopTier": captain_effect(top_tier_floor),
                "most": [captain_effect(top) for top in tops],
            }
        )
    return out


def sailing_ships_data(source: Source, version: str) -> DataPage:
    """The islands, artifacts and captains, and the loot and speed upgrade tables."""
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "ships": SHIPS,
            "upgrades": UPGRADES,
        },
        "islands": islands(source),
        "artifacts": artifacts(source),
        "captains": captains(source),
        "loot": upgrade_table(LOOT),
        "speed": upgrade_table(SPEED),
        "slots": [
            {"slot": one.slot, "captain": one.captain_cost, "ship": one.ship_cost}
            for one in source.repo(SailingSlotCostFacts).as_list
        ],
        "frames": [
            {"frame": one.frame, "from": one.level_from, "gridSquare": one.needs_grid_square}
            for one in source.repo(SailingShipFrameFacts).as_list
        ],
        "chests": sorted(
            ({"tier": one.tier, "chance": one.base_chance} for one in source.repo(SailingChestTierFacts).as_list),
            key=lambda one: one["tier"],
        ),
    }
    return DataPage(
        title="Module:SailingShips/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="SailingShips-data.json",
    )
