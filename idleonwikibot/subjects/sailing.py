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

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Noted
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Group, Subject, Table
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


#: The wiki's notes on the islands, artifacts and captains: one SailingNote call
#: per note (list, row, display= and note=), read through Module:Notes.
NOTES_PAGE, NOTE_TEMPLATE = "Data:Sailing Notes", "SailingNote"

#: Where an artifact's icon is filed under another name than its own.
ARTIFACT_ICON = {"Genie Lamp": "Genie Lamp (Sailing)"}

#: The forms' headings.
FORM_HEADS = ("Ancient", "Eldritch", "Sovereign", "Omnipotent", "Transcendent")


def _sailing(arg: str, list_: str, key: str | None = None, row: str | None = None) -> Noted:
    return Noted(arg, table=list_, key=key, row=row, page=NOTES_PAGE, template=NOTE_TEMPLATE)


def game_text(text: str, amount: Any = None) -> str:
    """The game's text as drawn: ``{`` is the artifact's amount, a value the game
    fills from a save (``}`` or ``$``) is X, and ``@`` is a line break; its
    running total ("Total Bonus: +}% coins") is left out."""
    text = re.sub(r"\s*Total[ _]Bonus:[^@]*", "", text)
    text = text.replace("{", f"{amount:.14g}" if isinstance(amount, (int, float)) else (str(amount) if amount else "X"))
    text = re.sub(r"[}$]", "X", text)
    text = re.sub(r"\s*@\s*", "<br>", text)
    text = re.sub(r"<br>(<br>)+", "<br>", text)
    return re.sub(r"<br>$", "", re.sub(r"^<br>", "", text))


def _upgrade_table(kind: str) -> Table:
    """A ship upgrade kind's costs, read down by upgrade: it stays a table, under two
    heading rows, each ship over the treasure it is paid in."""
    return Table(
        f"{kind}_rows", key="upgrade", form="table", head=False, notes=False,
        class_name="wikitable alterrows mw-collapsible mw-collapsed", head_rows=f"{kind}_heading",
        columns=[
            col.plain(None, "upgrade_shown", id="upgrade"),
            col.spread("costs", heads=lambda rows: [""] * len(rows[0]["costs"]) if rows else [], id="ship",
                       each=col.amount(field="cost", whole=True)),
            col.amount(None, "value", whole=True),
        ],
    )


class SailingShips(Subject):
    """The islands, artifacts and captains, the loot and speed upgrade tables, slots, frames and chests."""

    loot = _upgrade_table("loot")
    speed = _upgrade_table("speed")
    # Every island: its treasures, route distance, cloud unlock, captain EXP and
    # the artifacts it can turn up. A note's display= stands for its name.
    islands = Table(
        "island_rows", key="name", caption="Islands", title="name", collapsible=True, notes=False,
        columns=[
            col.plain("#", "number", id="index"),
            col.plain("Name", "name", noted=_sailing("display", "Islands", key="name")),
            col.template("Normal<br/>Treasure", "Icons", "Sailing Treasure {normal}", id="normal"),
            col.template("Rare<br/>Treasure", "Icons", "Sailing Treasure {rare}", id="rare"),
            col.amount("Route Distance<br/>Value", "distance", whole=True),
            col.amount("Cloud Unlock<br/>Value", "cloud", whole=True),
            col.amount("Captain EXP<br/>Gained", "exp", whole=True),
            col.list_of("Possible Relics", "relics", col.template(None, "Icons", "{icon}", text="{name}"),
                        id="relics", sep=", "),
        ],
    )
    # Every artifact under its island: the main bonus, and each form's. A note's
    # display= stands for the main bonus, its note= follows it.
    artifacts = Table(
        "artifact_rows", key="name", caption="Artifacts", title="name", notes=False,
        group=Group("island", title="{island_heading}", style="text-align:center"),
        columns=[
            col.template("Name", "Icons", "{icon}", id="name", text="{name}"),
            col.plain("Main Effect", "main", noted=_sailing("display", "Artifacts", key="name"),
                      then=[col.plain(noted=_sailing("note", "Artifacts", key="name"), before=" ")]),
            col.spread("forms", heads=list(FORM_HEADS), id="form", each=col.plain),
        ],
    )
    # Each captain bonus: the least it rolls and the most at each tier, under two
    # heading rows; a note's display= stands for a bonus's effect, and the
    # after note is a row under the table. Effects compared across tiers: it
    # stays a table.
    captains = Table(
        "captain_rows", key="index", caption="Captains", form="table", head=False, notes=False,
        head_rows="captain_heading", last_row=_sailing("display", "Captains", row="after"),
        columns=[
            col.template(None, "Icons", "Captain Effect {index}", id="icon"),
            col.plain(None, "effect", noted=_sailing("display", "Captains", key="index")),
            col.amount(None, "least", whole=True),
            col.spread("most", heads=lambda rows: [""] * len(rows[0]["most"]) if rows else [], id="most",
                       each=col.amount(field="value", whole=True)),
        ],
    )
    slots = Table(
        "slot_rows", key="key", caption="Slot Unlock Costs", form="table", notes=False,
        columns=[
            col.plain("Slot:", "what"),
            col.spread("slots", heads=lambda rows: rows[0]["slot_heads"] if rows else [], id="s",
                       each=col.amount(field="value")),
        ],
    )
    frames = Table(
        "frame_rows", key="key", caption="Ships", form="table", notes=False,
        columns=[
            col.plain("Level", "what"),
            col.spread("frames", heads=lambda rows: rows[0]["frame_heads"] if rows else [], id="f",
                       each=col.template(None, "Icons", "Sailing Ship Tier {tier}")),
        ],
    )
    chests = Table(
        "chest_rows", key="tier", caption="Chests", form="table", notes=False,
        columns=[
            col.picture("", file="Sail Chest {tier}.png", id="chest"),
            col.picture("Name", file="Sail Chest {tier} - Name.png", id="name"),
            col.chance("Base Chance", "chance"),
        ],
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
             "relics": [{"icon": ARTIFACT_ICON.get(name, name), "name": name} for name in one["artifacts"]]}
            for one in islands(self.source)
        ]

    def artifact_rows(self) -> list[dict[str, Any]]:
        by_name = {one["name"]: one for one in artifacts(self.source)}
        out = []
        for island in islands(self.source):
            heading = (f"[[File:Sailing Treasure {island['treasures'][0]}.png|30px|link=]] {island['name']} "
                       f"(#{island['index'] + 1})")
            for name in island["artifacts"]:
                one = by_name[name]
                out.append({
                    "name": name, "icon": ARTIFACT_ICON.get(name, name), "island": island["name"],
                    "island_heading": heading, "main": game_text(one["bonus"], one["bonusQty"]),
                    "forms": [game_text(form) if form else "&mdash;" for form in one["forms"]],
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
        heads = [f"{max(1, int(one.level_from))}" + (" (with its grid square)" if one.needs_grid_square else "")
                 for one in frames]
        return [{"key": "image", "what": "Image", "frame_heads": heads,
                 "frames": [{"tier": int(one.frame) + 1} for one in frames]}]

    def chest_rows(self) -> list[dict[str, Any]]:
        return sorted(({"tier": one.tier, "chance": one.base_chance}
                       for one in self.source.repo(SailingChestTierFacts).as_list), key=lambda one: one["tier"])

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:SailingShips`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        return {
            "islands": islands(source),
            "artifacts": artifacts(source),
            "captains": captains(source),
            "loot": upgrade_table(LOOT),
            "speed": upgrade_table(SPEED),
            "slots": [{"slot": one.slot, "captain": one.captain_cost, "ship": one.ship_cost}
                      for one in source.repo(SailingSlotCostFacts).as_list],
            "frames": [{"frame": one.frame, "from": one.level_from, "gridSquare": one.needs_grid_square}
                       for one in source.repo(SailingShipFrameFacts).as_list],
            "chests": self.chest_rows(),
        }
