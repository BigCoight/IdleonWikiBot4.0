"""``Module:Construction/data.json``: the board's flag requirements, and the Tiny and Jewel Cog tiers.

`ConstructionFlagSlotRepo` holds every slot of the main board and the tiny
columns, each with its row, column and the flag requirement the board shows
(``WorkbenchStuff("FlagReq", slot)``). Each slot is ``{"requirement": n}``, or
``{"open": true}`` for one a new account starts with open.

`TinyCogRollFacts` holds how a new Tiny Cog is rolled; ``tinyCogs`` gives each
tier's chance with no bonus to the roll (T1 first), and how many kinds a cog
can be, each as likely; ``bonuses`` (`TinyCogBonusFacts`) each kind's label and
its multiplier at each tier, ``1 + SmallCogBonus / 100``.

`JewelCogTierFacts` holds each Jewel Cog tier: ``jewelCogs`` gives its name, the
chance a new cog stops at it and reaches it or better, and the boost it rolls
(none on the first tier).

``boostCogs`` (`BoostCogTierRepo`) gives each cog tier's chance of a boost and,
given one, each area's chance (by the cog's name for it) and each stat's chance
and range. ``refineryRanks`` (`RefinerySaltRankRepo`) gives each salt rank's
cost multiplier, power per cycle and power cap; ``salts`` (`RefineryCostRepo`,
`RefineryUnlockFacts`) each salt's materials and what it costs to unlock. A salt
whose materials include the game's ``FillerMaterial`` is not released and is
left out.

``basicCogs`` (`BasicCogTierRepo`, `BasicCogBodyFacts`) gives each cog tier's
name, the Construction level it starts at and its highest body suffix, and each
body's code and name (the broken one first, then one stat, then more).

The keys the unconverted ``Module:Construction`` reads are published beside
the declared tables until nothing reads them.
"""

from __future__ import annotations

import math
import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world3.tiny_cog_roll import TINY_COG_ROLL
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world3.basic_cog_repo import BasicCogBodyFacts, BasicCogTierRepo
from idleonwikibot.repos.world3.boost_cog_tier_repo import BoostCogTierRepo
from idleonwikibot.repos.world3.construction_flag_slot_repo import (
    ConstructionFlagSlotRepo,
)
from idleonwikibot.repos.world3.jewel_cog_tier_facts import JewelCogTierFacts
from idleonwikibot.repos.world3.refinery_cost_repo import RefineryCostRepo
from idleonwikibot.repos.world3.refinery_salt_rank_repo import RefinerySaltRankRepo
from idleonwikibot.repos.world3.refinery_unlock_facts import RefineryUnlockFacts
from idleonwikibot.repos.world3.tiny_cog_bonus_facts import TinyCogBonusFacts


def _board(source: Source, kind: str) -> list[list[Any]]:
    """The board's slots as rows, top to bottom, each left to right."""
    rows: dict[int, dict[int, Any]] = {}
    for one in source.repo(ConstructionFlagSlotRepo).as_list:
        if one.board == kind:
            slot = {"open": True} if one.requirement is None else {"requirement": one.requirement}
            rows.setdefault(one.row, {})[one.column] = slot
    return [[cells[column] for column in sorted(cells)] for _row, cells in sorted(rows.items())]


def _tiny_cogs(source: Source) -> dict[str, Any]:
    roll = source.repo(published(TINY_COG_ROLL)).row()
    assert roll is not None, "the tiny_cog_roll code fact is missing: run extract --facts-only"
    bonuses: dict[int, dict[str, Any]] = {}
    for one in source.repo(TinyCogBonusFacts).as_list:
        kind = bonuses.setdefault(one.kind, {"label": one.label, "multipliers": []})
        kind["multipliers"].append(1 + one.bonus / 100)
    return {
        "kinds": roll.kinds,
        "tiers": [{"tier": at, "chance": chance} for at, chance in enumerate(roll.tier_chances(), start=1)],
        "bonuses": [bonuses[kind] for kind in sorted(bonuses)],
    }


def _jewel_cogs(source: Source) -> list[dict[str, Any]]:
    tiers = source.repo(JewelCogTierFacts).as_list
    assert tiers, "the jewel_cog_roll code fact is missing: run extract --facts-only"
    return [
        {"name": one.name, "chance": one.chance, "chanceOrBetter": one.chance_or_better,
         "boost": [one.boost_low, one.boost_high] if one.boost_low is not None else None}
        for one in tiers
    ]


#: The game's placeholder material: a salt that asks for it is not released.
FILLER = "FillerMaterial"


def _boost_cogs(source: Source) -> list[dict[str, Any]]:
    return [
        {"name": one.name, "boostChance": one.boost_chance,
         "areas": [{"area": a.area, "name": a.name, "chance": a.chance} for a in one.areas],
         "stats": [{"label": s.label, "chance": s.chance, "range": [s.low, s.high]} for s in one.stats]}
        for one in source.repo(BoostCogTierRepo).as_list
    ]


def _basic_cogs(source: Source) -> dict[str, Any]:
    return {
        "tiers": [{"name": one.name, "fromLevel": one.from_level, "most": one.most}
                  for one in source.repo(BasicCogTierRepo).as_list],
        "bodies": [{"code": one.code, "name": one.name, "rank": one.rank}
                   for one in source.repo(BasicCogBodyFacts).as_list],
    }


def _salts(source: Source) -> list[dict[str, Any]]:
    unlocks = source.repo(RefineryUnlockFacts)
    out: list[dict[str, Any]] = []
    for index, one in enumerate(source.repo(RefineryCostRepo).as_list):
        if any(str(part.item) == FILLER for part in one.cost):
            continue
        unlock = unlocks.get(str(index))
        out.append({
            "salt": source.item_name(str(one.name)),
            "costs": [{"item": source.item_name(str(part.item)), "quantity": part.quantity} for part in one.cost],
            "unlock": unlock.cost if unlock is not None and unlock.cost else None,
            "unlockSalt": out[-1]["salt"] if out and unlock is not None and unlock.cost else None,
        })
    return out


def _refinery_ranks(source: Source) -> list[dict[str, Any]]:
    return [
        {"rank": one.rank, "costMulti": one.cost_multiplier, "perCycle": one.power_per_cycle, "cap": one.power_cap}
        for one in source.repo(RefinerySaltRankRepo).as_list
    ]


#: The cog pictures' words for a tier and an area, where they are not the game's.
TIER_FILE = {"Ulti": "Ultimate"}
AREA_FILE = {"corners": "Corner"}

#: The pictures' word for a body, where it is not the game's: the broken body
#: is the plain word, and A0 and A4 are the word with B.
BODY_FILE = {"A00": "Cog", "A0": "CogB", "A4": "DeckeredB"}


def _tier(name: str) -> str:
    return TIER_FILE.get(name, name)


def _area(area: str) -> str:
    return AREA_FILE.get(area, area[:1].upper() + area[1:])


def _percent(value: float) -> float:
    """A share as the tables write it: a percentage to two places."""
    return math.floor(float(value) * 10000 + 0.5) / 100


def _slot(one: dict[str, Any]) -> dict[str, Any]:
    """A flag slot: X where a new account starts with it open, else its requirement."""
    return {"kind": "open" if one.get("open") else "requirement", "requirement": one.get("requirement")}


#: A flag slot's cell.
SLOT = col.choose(by=Field("kind"), kinds={"open": col.plain(value=lambda one: "X", field="x_mark"),
                                           "requirement": col.amount(field="requirement")})


def _with_picture(**picture: Any) -> Any:
    """A tier's cell: so much and the cog's picture, or Not Available."""
    return col.choose(by=Field("kind"), kinds={
        "cog": col.picture(file=lambda entry: entry.get("cog_file") or "", id="cog", **picture),
        "none": col.plain(field="text"),
    })


class Construction(Subject):
    """The flag boards, the Tiny, Jewel, Basic and Boost Cogs, and the Refinery."""

    flags = Table(
        "flag_rows", key="row", caption="Flags", head=False, style="text-align:center;", notes=False,
        head_rows="flag_heading",
        columns=[col.spread("slots", heads=lambda rows: [""] * len(rows[0]["slots"]) if rows else [], each=SLOT, id="c")],
    )
    tinyFlags = Table(
        "tiny_flag_rows", key="row", caption="Tiny Flags", head=False, style="text-align:center;", notes=False,
        head_rows="tiny_flag_heading",
        columns=[col.spread("slots", heads=lambda rows: [""] * len(rows[0]["slots"]) if rows else [], each=SLOT, id="c")],
    )
    # Each tier: the chance a new Tiny Cog is it, and what each kind of cog gives
    # at it, as the board writes it: a multiplier, its label the board's.
    tinyCogs = Table(
        "tiny_cog_rows", key="tier", caption="Tiny Cog Tiers", form="table", style="text-align:center;", notes=False,
        columns=[
            col.plain("Tier", "tier_shown", id="tier"),
            col.chance("Chance", "chance"),
            col.spread("multipliers", heads=lambda rows: rows[0]["kind_heads"] if rows else [], each=col.plain, id="k"),
        ],
    )
    jewelCogs = Table(
        "jewel_rows", key="name", caption="Jewel Cogs", notes=False,
        columns=[
            col.picture("Type", file="{name}.png", id="type", name="name"),
            col.chance("Chance", "chance"),
            col.chance("Chance or Better", "chance_or_better", id="better"),
            # A boost range, low to high percent, or a dash for a tier that rolls none.
            col.choose("Boost Bonus", by=Field("boost_kind"), id="boost", kinds={
                "range": col.amount(field="boost_low", then=[col.amount(field="boost_high", before="–", after="%")]),
                "none": col.plain(field="boost_none"),
            }),
        ],
    )
    # A tier rolls a body of rank 0 to its most; the broken body on every tier.
    # The first tier is given below every threshold, from level 1.
    basicCogs = Table(
        "basic_rows", key="code", caption="Basic Cogs", form="table", collapsible=True,
        style="text-align: center; width:100%;",
        columns=[
            col.plain("Type", "type"),
            col.spread("tiers", heads=lambda rows: rows[0]["tier_heads"] if rows else [], id="t",
                       each=_with_picture(size=45, link=False)),
        ],
    )
    boostCogs = Table(
        "boost_rows", key="area", caption="Boost Cogs", form="table", collapsible=True,
        style="text-align: center; width:100%;",
        columns=[
            col.plain("Type", "type"),
            col.spread("tiers", heads=lambda rows: rows[0]["tier_heads"] if rows else [], id="t",
                       each=col.choose(by=Field("kind"), kinds={
                           "cog": col.amount(field="pct", after="%", then=[
                               col.picture(file=lambda entry: entry.get("cog_file") or "", id="cog", size=45,
                                           link=False, before=" ")]),
                           "none": col.plain(field="text"),
                       })),
            col.picture("Boost Area", file="{boost_file}", id="area", link=False),
        ],
    )
    # A stat's type cell is the wiki's description of it: a note's type=.
    boostBonuses = Table(
        "bonus_rows", key="label", caption="Boost Bonuses", form="table", collapsible=True,
        columns=[
            col.plain("Type", "label", id="type"),
            col.list_of("Chance", "chances", col.plain(field="tier", after=": ", then=[
                col.amount(field="pct", after="%")]), id="chance", sep="<br />"),
            col.list_of("Strength", "ranges", col.plain(field="tier", after=": ", then=[
                col.amount(field="low", after="-"), col.amount(field="high", after="%")]), id="strength", sep="<br />"),
        ],
    )
    refineryRanks = Table(
        "rank_rows", key="rank", caption="Refinery Salt Production", form="table", collapsible=True,
        style="text-align:center;", notes=False,
        columns=[
            col.number("Rank", "rank", format="%d★"),
            col.amount("Cost Multi.", "cost_multi", id="cost", after="x"),
            col.amount("Power/Cycle", "per_cycle", id="cycle", after="x"),
            col.amount("Power Cap", "cap"),
            col.amount("Cycles to Rank", "cycles"),
            col.amount("Efficiency", "efficiency", after="%"),
        ],
    )
    salts = Table(
        "salt_rows", key="salt", caption="Refinery", form="upgrade", sortable=True, collapsible=True,
        style="clear:left; width:100%;", notes=False,
        columns=[
            col.item("Salt Tier", "salt"),
            col.spread("costs", heads=lambda rows: [f"Resource {at}" for at in range(1, max(
                (len(one["costs"]) for one in rows), default=0) + 1)], id="r", each=col.amount(
                field="quantity", then=[col.picture(file=lambda entry: entry.get("item_file") or "", id="item",
                                                    size=50, link=Field("item"), before=" ")])),
            col.amount("Unlock Cost", "unlock", empty="", then=[
                col.picture(file="{unlock_file}", id="unlock_salt", size=50, link=Field("unlock_salt"), before=" ")]),
        ],
    )

    def flag_rows(self) -> list[dict[str, Any]]:
        return [{"row": at, "slots": [_slot(one) for one in slots]}
                for at, slots in enumerate(_board(self.source, "main"), 1)]

    def flag_heading(self, rows: list[dict[str, Any]]) -> list[str]:
        return [f'! colspan="{len(rows[0]["slots"])}" | Main Board Flag Requirements'] if rows else []

    def tiny_flag_rows(self) -> list[dict[str, Any]]:
        return [{"row": at, "slots": [_slot(one) for one in slots]}
                for at, slots in enumerate(_board(self.source, "tiny"), 1)]

    def tiny_flag_heading(self, rows: list[dict[str, Any]]) -> list[str]:
        if not rows:
            return []
        width = len(rows[0]["slots"])
        return [f'! colspan="{width}" | Tiny Cogs', "! " + " !! ".join(f"Column {at}" for at in range(1, width + 1))]

    def tiny_cog_rows(self) -> list[dict[str, Any]]:
        cogs = _tiny_cogs(self.source)
        kinds = cogs["bonuses"]
        heads = [re.sub(r"^x\s*", "", one["label"]).strip() for one in kinds]
        out = []
        for at, one in enumerate(cogs["tiers"]):
            multipliers = [kind["multipliers"][at] if at < len(kind["multipliers"]) else None for kind in kinds]
            out.append({"tier": one["tier"], "tier_shown": f"T{int(one['tier'])}", "chance": one["chance"],
                        "kind_heads": heads,
                        "multipliers": [f"{float(multi):.10g}x" if multi is not None else "&mdash;"
                                        for multi in multipliers]})
        return out

    def jewel_rows(self) -> list[dict[str, Any]]:
        return [
            {"name": one["name"], "chance": one["chance"], "chance_or_better": one["chanceOrBetter"],
             "boost_kind": "range" if one["boost"] else "none",
             "boost_low": one["boost"][0] if one["boost"] else None,
             "boost_high": one["boost"][1] if one["boost"] else None, "boost_none": None if one["boost"] else "—"}
            for one in _jewel_cogs(self.source)
        ]

    def basic_rows(self) -> list[dict[str, Any]]:
        cogs = _basic_cogs(self.source)
        heads = [f"{_tier(tier['name'])} (Lvl {int(tier['fromLevel'] or 1)}+)" for tier in cogs["tiers"]]
        out = []
        for body in cogs["bodies"]:
            cells = []
            for tier in cogs["tiers"]:
                if body["rank"] is None or body["rank"] <= tier["most"]:
                    file = f"{BODY_FILE.get(body['code'], body['name'])}_{_tier(tier['name'])}.png"
                    cells.append({"kind": "cog", "cog_file": file, "text": None})
                else:
                    cells.append({"kind": "none", "cog_file": None, "text": "Not Available"})
            out.append({"code": body["code"], "tier_heads": heads, "tiers": cells,
                        "type": body["name"] if body["rank"] is not None else f"{body['name']} (Broken)"})
        return out

    def boost_rows(self) -> list[dict[str, Any]]:
        tiers = _boost_cogs(self.source)
        heads = [f"{_tier(tier['name'])} ({_percent(tier['boostChance']):g}%)" for tier in tiers]
        order: dict[str, dict[str, Any]] = {}
        for at, tier in enumerate(tiers):
            for one in tier["areas"]:
                found = order.setdefault(one["area"], {"name": one["name"], "cells": {}})
                found["cells"][at] = {"kind": "cog", "pct": _percent(one["chance"]), "text": None,
                                      "cog_file": f"{_area(one['area'])}_{_tier(tier['name'])}.png"}
        none = {"kind": "none", "pct": None, "text": "Not Available", "cog_file": None}
        return [
            {"area": area, "type": f"{found['name']} ({_area(area)})", "tier_heads": heads,
             "boost_file": f"{found['name']} Boost.png",
             "tiers": [found["cells"].get(at, none) for at in range(len(tiers))]}
            for area, found in order.items()
        ]

    def bonus_rows(self) -> list[dict[str, Any]]:
        order: dict[str, dict[str, Any]] = {}
        for tier in _boost_cogs(self.source):
            for one in tier["stats"]:
                found = order.setdefault(one["label"], {"label": one["label"], "chances": [], "ranges": []})
                found["chances"].append({"tier": tier["name"], "pct": _percent(one["chance"])})
                found["ranges"].append({"tier": tier["name"], "low": one["range"][0], "high": one["range"][1]})
        return list(order.values())

    def rank_rows(self) -> list[dict[str, Any]]:
        return [
            {"rank": one["rank"], "cost_multi": one["costMulti"], "per_cycle": one["perCycle"], "cap": one["cap"],
             "cycles": math.floor(float(one["cap"]) / float(one["perCycle"])),
             "efficiency": _percent(float(one["perCycle"]) / float(one["costMulti"]))}
            for one in _refinery_ranks(self.source)
        ]

    def salt_rows(self) -> list[dict[str, Any]]:
        return [
            {"salt": one["salt"], "unlock": one["unlock"], "unlock_salt": one["unlockSalt"],
             "unlock_file": f"{one['unlockSalt']}.png" if one["unlockSalt"] else "",
             "costs": [{"quantity": part["quantity"], "item": part["item"], "item_file": f"{part['item']}.png"}
                       for part in one["costs"]]}
            for one in _salts(self.source)
        ]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Construction`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        return {
            "flags": _board(source, "main"),
            "tinyFlags": _board(source, "tiny"),
            "tinyCogs": _tiny_cogs(source),
            "jewelCogs": _jewel_cogs(source),
            "boostCogs": _boost_cogs(source),
            "basicCogs": _basic_cogs(source),
            "refineryRanks": _refinery_ranks(source),
            "salts": _salts(source),
        }
