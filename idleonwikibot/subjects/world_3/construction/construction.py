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
from collections.abc import Mapping
from typing import Any

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.max_levels import drawn_calls, max_level
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.part import said
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.core.wiki.table_heads import blank_heads, widest_heads
from idleonwikibot.models.world_3.construction.tiny_cog_roll import TinyCogRoll
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.rules.max_level_rules_facts import MaxLevelRulesFacts
from idleonwikibot.repos.world_3.atom_collider.atom_collider_repo import AtomColliderRepo
from idleonwikibot.repos.world_3.construction.basic_cog_repo import (
    BasicCogBodyFacts,
    BasicCogTierRepo,
)
from idleonwikibot.repos.world_3.construction.cog_tier import CogTier
from idleonwikibot.repos.world_3.construction.construction_building_repo import (
    ConstructionBuildingRepo,
)
from idleonwikibot.repos.world_3.construction.construction_flag_slot import (
    ConstructionFlagSlot,
)
from idleonwikibot.repos.world_3.construction.jewel_cog_tier_facts import (
    JewelCogTierFacts,
)
from idleonwikibot.repos.world_3.construction.refinery_cost_repo import RefineryCostRepo
from idleonwikibot.repos.world_3.construction.refinery_salt_rank_repo import (
    RefinerySaltRankRepo,
)
from idleonwikibot.repos.world_3.construction.refinery_unlock_facts import (
    RefineryUnlockFacts,
)
from idleonwikibot.repos.world_3.construction.tiny_cog_bonus_facts import (
    TinyCogBonusFacts,
)
from idleonwikibot.repos.world_3.construction.tiny_cog_roll_facts import TinyCogRollFacts
from idleonwikibot.repos.world_4.rift.rift_construct_mastery_facts import (
    RiftConstructMasteryFacts,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_obstruction_repo import (
    JellyObstructionRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_unlock_repo import (
    MenagerieUnlockRepo,
)
from idleonwikibot.repos.world_7.research.research_grid_bonus_repo import (
    ResearchGridBonusRepo,
)
from idleonwikibot.repos.world_7.research.research_shape_repo import ResearchShapeRepo


def _board(source: Source, kind: str) -> list[list[Any]]:
    """The board's slots as rows, top to bottom, each left to right."""
    rows: dict[int, dict[int, Any]] = {}
    for one in source.repo(ConstructionFlagSlot).as_list:
        if one.board == kind:
            slot = {"open": True} if one.requirement is None else {"requirement": one.requirement}
            rows.setdefault(one.row, {})[one.column] = slot
    return [[cells[column] for column in sorted(cells)] for _row, cells in sorted(rows.items())]


def _tiny_cogs(source: Source) -> dict[str, Any]:
    read = source.repo(TinyCogRollFacts).row()
    roll: TinyCogRoll = needs(read, "the tiny_cog_roll code fact")
    bonuses: dict[int, dict[str, Any]] = {}
    for one in source.repo(TinyCogBonusFacts).as_list:
        kind = bonuses.setdefault(one.kind, {"label": one.label, "multipliers": []})
        kind["multipliers"].append(1 + one.bonus / 100)
    # With the Menagerie unlock (a climb more, or a cap a tier higher) the tiers' chances change.
    unlocked = roll.tier_chances(unlocked=True) if roll.unlock is not None else []
    unlock = source.repo(MenagerieUnlockRepo).by_key.get(str(roll.unlock)) if unlocked else None
    # At the start cap every cog starts at its highest start tier, the most any bonus gives.
    most = roll.tier_chances(bonus=100 * roll.start_cap, unlocked=True)
    base = roll.tier_chances()
    # Where the unlock changes nothing without a start bonus (a higher cap no climb reaches),
    # its chances are not published and the table leaves their column out.
    if not roll.unlock_changes():
        unlocked = []
    return {
        "kinds": roll.kinds,
        "tiers": [{"tier": at, "chance": base[at - 1] if at <= len(base) else 0.0,
                   "chanceUnlocked": unlocked[at - 1] if unlocked else None, "chanceMost": most[at - 1]}
                  for at in range(1, len(most) + 1)],
        "start": {**_tiny_cog_start(source, roll), "unlockRaises": roll.unlock_raises},
        "unlock": None if unlock is None else {"text": str(unlock.text), "details": unlock.hover, "rank": unlock.rank},
        "bonuses": [bonuses[kind] for kind in sorted(bonuses)],
    }


def _tiny_cog_start(source: Source, roll: Any) -> dict[str, Any]:
    """What lifts a new Tiny Cog's start tier: the roll's Research square and Jelly Operation bonus.

    ``Grid_Bonus`` multiplies a square's bonus by the research shape over it (any shape's
    bonus, ``1 + Research[5][shape] / 100``) and by the multiplier of all grid bonuses.
    """
    square = source.repo(ResearchGridBonusRepo).by_key.get(str(roll.grid_bonus))
    jelly = source.repo(JellyObstructionRepo).by_key.get(str(roll.jelly_bonus))
    square = needs(square, "the research grid square the tiny cog roll names")
    jelly = needs(jelly, "the jelly obstruction the tiny cog roll names")
    shapes = [float(one.bonus) for one in source.repo(ResearchShapeRepo).as_list]
    return {
        "startCap": roll.start_cap,
        "climbs": roll.climbs,
        "climbChance": float(roll.climb_chance),
        "tierCap": roll.tier_cap,
        "square": {"name": str(square.name), "perLevel": float(square.bonus_per_level),
                   "maxLevel": int(square.max_level)},
        "shapes": [1 + min(shapes) / 100, 1 + max(shapes) / 100] if shapes else None,
        "jelly": {"name": str(jelly.name), "bonus": float(jelly.bonus_amount)},
    }


def _jewel_cogs(source: Source) -> list[dict[str, Any]]:
    tiers = source.repo(JewelCogTierFacts).as_list
    tiers = needs(tiers, "the jewel_cog_roll code fact")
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
        for one in source.repo(CogTier).as_list
    ]


def _basic_cogs(source: Source) -> dict[str, Any]:
    tiers = source.repo(CogTier)
    return {
        "tiers": [{"name": one.name, "fromLevel": basic.from_level, "most": basic.most}
                  for one in tiers.as_list if (basic := tiers.part(one, BasicCogTierRepo)) is not None],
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


#: The bonus flow's stat for a tower's raised max level (``WorkbenchStuff("ExtraMaxLvAtom")``).
TOWER_MAX = "WorkbenchStuff.ExtraMaxLvAtom"


class Construction(Subject):
    """The flag boards, the Tiny, Jewel, Basic and Boost Cogs, and the Refinery."""

    place = Place("Construction")

    flags = Table(
        "flag_rows",
        key="row",
        notes=False,
        values={"c_heads": blank_heads("slots"), "head_rows": "flag_heading"},
    )
    tinyFlags = Table(
        "tiny_flag_rows",
        key="row",
        notes=False,
        values={"c_heads": blank_heads("slots"), "head_rows": "tiny_flag_heading"},
    )
    # Each tier: the chance a new Tiny Cog is it, and what each kind of cog gives
    # at it, as the board writes it: a multiplier, its label the board's.
    tinyCogs = Table[Mapping[str, Json]](
        "tiny_cog_rows",
        key="tier",
        notes=False,
        values={"k_heads": lambda rows: rows[0]["kind_heads"] if rows else [], "start": "tiny_cog_start"},
    )
    jewelCogs = Table("jewel_rows", key="name", notes=False, files={"type_file": "{name}.png"})
    # A tier rolls a body of rank 0 to its most; the broken body on every tier.
    # The first tier is given below every threshold, from level 1.
    basicCogs = Table[Mapping[str, Json]]("basic_rows", key="code", values={"t_heads": lambda rows: rows[0]["tier_heads"] if rows else []})
    boostCogs = Table[Mapping[str, Json]](
        "boost_rows",
        key="area",
        files={"area_file": "{boost_file}"},
        values={"t_heads": lambda rows: rows[0]["tier_heads"] if rows else []},
    )
    # A stat's type cell is the wiki's description of it: a note's type=.
    boostBonuses = Table("bonus_rows", key="label")
    refineryRanks = Table("rank_rows", key="rank", notes=False)
    salts = Table(
        "salt_rows",
        key="salt",
        notes=False,
        files={"unlock_salt_file": "{unlock_file}"},
        values={"r_heads": widest_heads("costs", named="Resource {}".format)},
    )

    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def max_level_values(self) -> dict[str, Any]:
        """What raises each Construction tower's max level past its base, by base (``tower<base>``),
        with the towers each reaches (:mod:`core.wiki.max_levels`)."""
        rules = self.source.repo(MaxLevelRulesFacts).row()
        if rules is None:
            return {}
        buildings = list(self.source.repo(ConstructionBuildingRepo).as_list)
        atom_most = max_level(self.source, "AtomCollider.AtomMaxLv")["most"]
        atoms = self.source.repo(AtomColliderRepo).as_list
        masteries = self.source.repo(RiftConstructMasteryFacts)
        out: dict[str, Any] = {}
        for group in rules.towers:
            sources: list[dict[str, Any]] = []
            calls = [one for one in group.sources if "block" in one]
            drawn, unread = drawn_calls(self.source, TOWER_MAX, calls)
            for one in group.sources:
                if "atom" in one:
                    at = int(one["atom"])
                    atom = atoms[at] if at < len(atoms) else None
                    sources.append({"name": said(atom.name) if atom else f"Atom {at + 1}",
                                    "system": "Atom Collider", "page": "Atom Collider",
                                    "perLevel": one["times"], "per": "atom level",
                                    "most": None if atom_most is None else one["times"] * atom_most})
                elif "mastery" in one:
                    line = masteries.get(str(one["line"]))
                    sources.append({"name": said(line.bonus).title() if line else f"Construct Mastery {int(one['line']) + 1}",
                                    "system": "Construct Mastery", "page": "The Rift",
                                    "fixed": one["adds"], "most": one["adds"],
                                    **({"text": f"Reached at {line.level_required} total Construction levels"}
                                       if line else {})})
                elif "later" in one:
                    sources.append({"name": "Later shrines", "system": "Spelunking", "page": "Spelunking",
                                    "fixed": one["later"], "most": one["later"],
                                    "text": (f"Each shrine from the {int(one['from']) + 1}th on, while Spelunking currency "
                                             f"{int(one['currency']) + 1} is more than its place past the {one['from']}th")})
            sources.extend(drawn)
            if unread:
                self.source.version.problem(f"tower max level {group.base}: no game row for {', '.join(unread)}; left out")
            tops = [one["most"] for one in sources]
            adds = None if None in tops else sum(tops)
            out[f"tower{group.base}"] = {
                "base": group.base, "adds": adds, "most": None if adds is None else group.base + adds,
                "sources": sources,
                "appliesTo": [said(one.name) for one in buildings if int(one.max_level) == group.base],
            }
        return out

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
            unlock = cogs["unlock"]
            out.append({"tier": one["tier"], "tier_shown": f"T{int(one['tier'])}", "chance": one["chance"],
                        "chance_unlocked": one["chanceUnlocked"], "chance_most": one["chanceMost"],
                        "unlock_text": unlock["text"] if unlock else None,
                        "unlock_details": unlock["details"] if unlock else None, "unlock_rank": unlock["rank"] if unlock else None,
                        "kind_heads": heads,
                        "multipliers": [f"{figure(float(multi))}x" if multi is not None else "&mdash;"
                                        for multi in multipliers]})
        return out

    def tiny_cog_start(self, rows: list[dict[str, Any]]) -> dict[str, Any]:
        """What lifts a new cog's start tier, and the rule the module writes out."""
        start: dict[str, Any] = _tiny_cogs(self.source)["start"]
        return start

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
