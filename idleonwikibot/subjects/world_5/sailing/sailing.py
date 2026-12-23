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

An article's ``table|upgrade=<loot or speed>`` draws that kind's table. The
keys the unconverted ``Module:SailingShips`` reads are published beside the
declared tables until nothing reads them.
"""

from __future__ import annotations

import math
import re
from typing import Any

from idleonwikibot.core.bonuses.text_effect import capped
from idleonwikibot.core.wiki.effect_notes import mismatch_note
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.table_heads import blank_heads, first_row_values
from idleonwikibot.core.wiki.upgrade_caps import row_note
from idleonwikibot.overrides.constants import bot_parameter, pending
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.sailing.artifacts.sailing_artifact_repo import (
    SailingArtifactRepo,
)
from idleonwikibot.repos.world_5.sailing.captains.sailing_captain_bonus_repo import (
    SailingCaptainBonusRepo,
)
from idleonwikibot.repos.world_5.sailing.sailing_chest_tier_facts import (
    SailingChestTierFacts,
)
from idleonwikibot.repos.world_5.sailing.sailing_island_repo import SailingIslandRepo
from idleonwikibot.repos.world_5.sailing.sailing_ship_frame_facts import (
    SailingShipFrameFacts,
)
from idleonwikibot.repos.world_5.sailing.sailing_slot_cost_facts import (
    SailingSlotCostFacts,
)
from idleonwikibot.repos.world_6.sneaking.jade_emporium.emporium_unlock_facts import (
    EmporiumUnlockFacts,
)
from idleonwikibot.views.picture_index import PictureIndex

#: How many ships there are. The game creates `Boats` with a loop to 20.
SHIPS = pending(20)

#: How many upgrades the tables show, after upgrade 0.
UPGRADES = bot_parameter(150, why="how many upgrade levels the tables show")

#: The upgrade kinds, as `BoatUpgCostType` and `BoatUpgCostQty` number them.
LOOT = pending(0)
SPEED = pending(1)

#: The price below which the game floors a cost. At and above it the cost is
#: left as computed.
FLOORED_BELOW = bot_parameter(1_000_000, why="a bound, step or probe of the bot's own search, not a value of the game")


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


#: The list whose column 2 holds an island's artifact count: a Jade Emporium
#: upgrade raises one (`EmporiumUnlockFacts`; The Edge's to 4).
ISLAND_COUNTS, COUNT_COLUMN = "IslandInfobox", 2

#: The forms an artifact takes after its base, in the order the game lists them.
FORMS = ("ancient", "eldritch", "sovereign", "omnipotent", "transcendent", "verisimilitude")

#: The captain tiers the game rolls for, and its roll's constants
#: (`CaptainPedastalBonusQTYGen`).
CAPTAIN_TIERS = pending(7)
CAPTAIN_SCALE = bot_parameter(0.15, why="a bound, step or probe of the bot's own search, not a value of the game")
TIER_BASE = pending(0.5)
TIER_STEP = pending(0.8)
TOP_TIER_FLOOR = pending(0.65)


def islands(source: Source) -> list[dict[str, Any]]:
    """Every island in the game's order, with its treasures and its artifacts.

    Island *i* (from 0) pays treasures ``2i+1`` and ``2i+2``: the chest draws
    ``SailT(1+2*island)``, and `TreasureGoldBarConvert` pairs treasure *t* with
    island ``floor(t/2)``. Its artifacts are the next ``count`` rows of
    `SailingArtifactRepo` after every earlier island's, as every Sailing screen counts
    them, with an island's count as a Jade Emporium upgrade raises it (`EmporiumUnlockFacts`).
    """
    names = [name for name, _ in source.repo(SailingArtifactRepo).items()]
    raised = {one.set_at[0]: one.set_value for one in source.repo(EmporiumUnlockFacts).as_list
              if one.set_list == ISLAND_COUNTS and one.set_at[1:] == [COUNT_COLUMN] and one.set_value is not None}
    out: list[dict[str, Any]] = []
    at = 0
    for index, (name, island) in enumerate(source.repo(SailingIslandRepo).items()):
        count = int(raised.get(index, island.artifacts))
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


#: The wiki's notes on the islands, artifacts and captains: one TableNote call
#: per note (list, row, display= and note=), read through Module:Notes.
NOTES_PAGE, NOTE_TEMPLATE = "Data:Sailing Notes", "TableNote"

def artifact_icon(source: Source, name: str) -> str:
    """The wiki file stem an artifact's icon is filed under, from the picture index (its
    rule tries ``<name> (Sailing)`` before ``<name>``, so an artifact named like a drop,
    Genie Lamp, keeps its own picture); its name where the wiki holds none."""
    return PictureIndex.for_version(source.version).of("SailingArtifactRepo", name).file.removesuffix(".png") or name


def game_text(text: str, amount: Any = None) -> str:
    """The game's text as drawn: ``{`` is the artifact's amount, a value the game
    fills from a save (``}`` or ``$``) is X, and ``@`` is a line break; its
    running total ("Total Bonus: +}% coins") is left out."""
    text = re.sub(r"\s*Total[ _]Bonus:[^@]*", "", text)
    text = text.replace("{", f"{figure(amount, 14)}" if isinstance(amount, (int, float)) else (str(amount) if amount else "X"))
    text = re.sub(r"[}$]", "X", text)
    text = re.sub(r"\s*@\s*", "<br>", text)
    text = re.sub(r"<br>(<br>)+", "<br>", text)
    return re.sub(r"<br>$", "", re.sub(r"^<br>", "", text))


class SailingShips(Subject):
    """The islands, artifacts and captains, the loot and speed upgrade tables, slots, frames and chests."""

    place = Place("Sailing")

    # A ship upgrade kind's costs: each ship over the treasure it is paid in.
    loot = Table("loot_rows", key="upgrade", notes=False,
                 values={"head_rows": "loot_heading", "ship_heads": blank_heads("costs")})
    speed = Table("speed_rows", key="upgrade", notes=False,
                  values={"head_rows": "speed_heading", "ship_heads": blank_heads("costs")})
    # Every island: its treasures, route distance, cloud unlock, captain EXP and
    # the artifacts it can turn up. A note's display= stands for its name.
    islands = Table("island_rows", key="name", notes=False)
    # Every artifact under its island: the main bonus, and each form's. A note's
    # display= stands for the main bonus, its note= follows it.
    artifacts = Table("artifact_rows", key="name", notes=False)
    # Each captain bonus: the least it rolls and the most at each tier, under two
    # heading rows; a note's display= stands for a bonus's effect, and the
    # after note is a row under the table. Effects compared across tiers: it
    # stays a table.
    captains = Table(
        "captain_rows",
        key="index",
        notes=False,
        values={"most_heads": blank_heads("most"), "head_rows": "captain_heading"},
    )
    slots = Table(
        "slot_rows",
        key="key",
        notes=False,
        values={"s_heads": first_row_values("slot_heads")},
    )
    frames = Table(
        "frame_rows",
        key="key",
        notes=False,
        values={"f_heads": first_row_values("frame_heads"),
                "f_notes": first_row_values("frame_notes")},
    )
    chests = Table(
        "chest_rows",
        key="tier",
        notes=False,
        files={"chest_file": "Sail Chest {tier}.png", "name_file": "Sail Chest {tier} - Name.png"},
    )

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """``table|upgrade=<loot or speed>`` draws that kind's table."""
        found = re.match(r"^\|upgrade=(loot|speed)(.*)$", args) if function == "table" else None
        return (found.group(1), found.group(2)) if found else (function, args)

    def _upgrades(self, kind: int) -> list[dict[str, Any]]:
        table = upgrade_table(kind)
        return [
            {"upgrade": row["upgrade"], "upgrade_shown": str(row["upgrade"]), "value": row["value"],
             "costs": [{"cost": cost} for cost in row["costs"]] if row["costs"] else
             [{"cost": None} for _ in table["costTypes"]], "cost_types": table["costTypes"]}
            for row in table["rows"]
        ]

    def _heading(self, rows: list[dict[str, Any]]) -> list[str]:
        if not rows:
            return []
        types = rows[0]["cost_types"]
        ships = "!!".join(str(at) for at in range(1, len(types) + 1))
        icons = "!!".join(f"[[File:Sailing Treasure {kind}.png|36px|link=]]" for kind in types)
        return [f"! Ship !!{ships}!!rowspan=2|Resulting<br/>Value", f"!Upg#\n!{icons}"]

    def loot_rows(self) -> list[dict[str, Any]]:
        return self._upgrades(LOOT)

    def speed_rows(self) -> list[dict[str, Any]]:
        return self._upgrades(SPEED)

    def loot_heading(self, rows: list[dict[str, Any]]) -> list[str]:
        return self._heading(rows)

    def speed_heading(self, rows: list[dict[str, Any]]) -> list[str]:
        return self._heading(rows)

    def island_rows(self) -> list[dict[str, Any]]:
        return [
            {"name": one["name"], "number": str(one["index"] + 1), "normal": one["treasures"][0],
             "rare": one["treasures"][1], "distance": one["distance"], "cloud": one["cloudUnlock"],
             "exp": one["captainExp"],
             "relics": [{"icon": artifact_icon(self.source, name), "name": name} for name in one["artifacts"]]}
            for one in islands(self.source)
        ]

    def artifact_rows(self) -> list[dict[str, Any]]:
        by_name = {one["name"]: one for one in artifacts(self.source)}
        # Where the game's code applies less than an artifact's text says (core.bonuses.text_effect).
        notes = {found.key: mismatch_note(found) for found in capped(self.source.repo(SailingArtifactRepo).as_list)}
        notes |= {name: note for island in islands(self.source) for name in island["artifacts"]
                  if (note := row_note(self.source, SailingArtifactRepo, name)) is not None}
        out = []
        for island in islands(self.source):
            heading = (f"[[File:Sailing Treasure {island['treasures'][0]}.png|30px|link=]] {island['name']} "
                       f"(#{island['index'] + 1})")
            for name in island["artifacts"]:
                one = by_name[name]
                out.append({
                    "name": name, "icon": artifact_icon(self.source, name), "island": island["name"],
                    "island_heading": heading, "main": game_text(one["bonus"], one["bonusQty"]),
                    "forms": [game_text(form) if form else "&mdash;" for form in one["forms"]],
                    "effectNote": notes.get(name),
                })
        return out

    def captain_rows(self) -> list[dict[str, Any]]:
        return [
            {"index": one["index"], "effect": re.sub(r"^\+?\{", "", one["bonus"]), "least": one["least"],
             "most": [{"value": value} for value in one["most"]]}
            for one in captains(self.source)
        ]

    def captain_heading(self, rows: list[dict[str, Any]]) -> list[str]:
        tiers = len(rows[0]["most"]) if rows else 0
        heads = "!!".join(str(tier) for tier in range(tiers))
        return [f"! rowspan=2| Icon !! rowspan=2| Effect !! rowspan=2| Min\n! colspan={tiers}| Max Effect*", f"!{heads}"]

    def slot_rows(self) -> list[dict[str, Any]]:
        slots = [{"slot": one.slot, "captain": one.captain_cost, "ship": one.ship_cost}
                 for one in self.source.repo(SailingSlotCostFacts).as_list]
        heads = [f"{int(one['slot'])}" for one in slots]
        return [
            {"key": "captain", "what": "Captain Slots", "slot_heads": heads,
             "slots": [{"value": one["captain"]} for one in slots]},
            {"key": "ship", "what": "Ship Slots", "slot_heads": heads,
             "slots": [{"value": one["ship"]} for one in slots]},
        ]

    def frame_rows(self) -> list[dict[str, Any]]:
        frames = list(self.source.repo(SailingShipFrameFacts).as_list)
        heads = [f"{max(1, int(one.level_from))}" for one in frames]
        # What a frame waits on besides its level, for the module to put in a tooltip: "" where nothing.
        notes = [" and ".join(part for part in (
            "with its grid square" if one.needs_grid_square else "",
            "Menagerie unlock" if one.needs_menagerie_unlock else "") if part)
            for one in frames]
        return [{"key": "image", "what": "Image", "frame_heads": heads, "frame_notes": notes,
                 "frames": [{"tier": int(one.frame) + 1} for one in frames]}]

    def chest_rows(self) -> list[dict[str, Any]]:
        return sorted(({"tier": one.tier, "chance": one.base_chance}
                       for one in self.source.repo(SailingChestTierFacts).as_list), key=lambda one: one["tier"])
