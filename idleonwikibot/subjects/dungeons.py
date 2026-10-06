"""``Module:Dungeons/data.json``: the Dungeon ranks, party sizes, traits, Flurbo shop and enhancers.

- **Ranks** (`DungeonRankFacts`): every rank the game ships an icon for, 1 to
  the highest, with the icon's asset name. The game holds no table of ranks.
- **Party** (`DungeonPartyDropFacts`): the drop rate multiplier per member by
  party size, from the game's ``DropRate_Adjust``.
- **Traits** (`DungeonTraitRepo`): each trait set, the rank it opens at and its
  traits.
- **Shop** (`DungeonFlurboShopRepo`): each Flurbo shop item in the game's order,
  its item id, name, description, cost and whether it waits on the one before.
- **Enhancers** (`DungeonEnhancementRepo`): each enhancer tier's stats and ranges.
- **Passives** (`DungeonPassiveRepo`): the Dungeon's and the Flurbo shop's
  passive stats: each set's most level, and each passive's name, unit, curve
  (`DungeonPassive.bonus_curve`) and value at the most level, rounded to a
  tenth as the dungeon screen writes it.

The shop is three tables, one a group; an article's ``shop|group=<group>`` call
draws that group's. The keys the unconverted ``Module:Dungeons`` reads are
published beside the declared tables until nothing reads them.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field, Noted
from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.dungeons.dungeon_passive import (
    DungeonPassive,
    DungeonPassiveSet,
)
from idleonwikibot.repos.dungeons.dungeon_enhancement_repo import DungeonEnhancementRepo
from idleonwikibot.repos.dungeons.dungeon_flurbo_shop_repo import DungeonFlurboShopRepo
from idleonwikibot.repos.dungeons.dungeon_party_drop_facts import DungeonPartyDropFacts
from idleonwikibot.repos.dungeons.dungeon_passive_repo import DungeonPassiveRepo
from idleonwikibot.repos.dungeons.dungeon_rank_facts import DungeonRankFacts
from idleonwikibot.repos.dungeons.dungeon_trait_repo import DungeonTraitRepo


def _passive(one: DungeonPassive, most: int | None) -> dict[str, Any]:
    """One passive: its name, unit, curve and value at the most level."""
    curve = one.bonus_curve
    return {
        "name": str(one.effect),
        "unit": str(one.unit).replace("_", ""),
        **({"curve": drawn} if curve is not None and (drawn := fitted_curve(curve)) is not None else {}),
        **({"most": round(curve.at(most), 1)} if curve is not None and most is not None else {}),
    }


def _passives(source: Source) -> list[dict[str, Any]]:
    """Each source's passives, with the most level they are bought to."""
    out = []
    for one in source.repo(DungeonPassiveRepo).as_list:
        assert isinstance(one, DungeonPassiveSet)
        out.append({"source": one.source, "maxLevel": one.max_level,
                    "passives": [_passive(passive, one.max_level) for passive in one.passives]})
    return out


def _payload(source: Source) -> dict[str, Any]:
    return {
        "ranks": [{"rank": one.rank, "icon": one.icon} for one in source.repo(DungeonRankFacts).as_list],
        "party": [
            {"size": one.size, "multiplier": one.drop_rate_multiplier}
            for one in source.repo(DungeonPartyDropFacts).as_list
        ],
        "traits": [
            {"set": str(one.name), "rank": one.rank, "traits": [str(trait) for trait in one.traits]}
            for one in source.repo(DungeonTraitRepo).as_list
        ],
        "shop": [
            {"id": str(one.int_id), "item": source.item_name(str(one.int_id)), "name": str(one.display_name),
             "description": str(one.description), "cost": one.cost, "afterPrevious": bool(one.no_purchases)}
            for one in source.repo(DungeonFlurboShopRepo).as_list
        ],
        "enhancers": [
            {"tier": one.tier, "effect": str(one.effect), "range": [one.minimum, one.maximum]}
            for one in source.repo(DungeonEnhancementRepo).as_list
        ],
        "passives": _passives(source),
    }


#: The game ships ranks 72 to 79 with the same picture as rank 71, byte for
#: byte; the wiki holds it once, as Dung_Rank71.
SAME = {f"Dung_Rank{rank}": "Dung_Rank71" for rank in range(72, 80)}

#: The Flurbo shop's groups, by the start of an item's id.
GROUPS = {"keychains": "Key", "talents": "TalentBook", "gear": "Equipment"}

#: The cost column's heading: the Flurbo credit's picture.
COST = "[[File:Dungeon Credits Flurbo Edition.png|24px|link=]] Cost"


def _shop(group: str) -> Table:
    """One group of the Flurbo shop: each item, its description and cost, and, but
    for the keychains, what opens it. A price is exact, so it is written in full."""
    return Table(
        f"{group}_rows", key="at", caption={"keychains": "Keychains", "talents": "Talent Books",
                                            "gear": "Equipment"}[group], form="upgrade",
        columns=[
            col.choose("Item", by=Field("item_kind"), id="item", kinds={
                "talent": col.template(None, "TalentIcon", "{talent}", "Special Talents", "y"),
                "item": col.item(field="item"),
                "name": col.plain(field="name"),
            }),
            col.plain("Description", "description"),
            col.number(COST, "cost", commas=True),
            col.plain("Unlock Req", "unlock", trim=True),
        ],
    )


class Dungeons(Subject):
    """The Dungeon ranks, party sizes, traits, Flurbo shop and enhancers, and the passives."""

    # Every rank the game ships an icon for, ten to a row: the row's heading is its
    # tens, the column's its units, so rank 23 is in row 20, column 3. A grid read
    # by its row and column headings: it stays a table.
    ranks = Table(
        "rank_rows", key="tens", caption="Dungeon Ranks", form="table", notes=False,
        columns=[
            col.plain("+", "tens", bold=True),
            col.spread("icons", heads=[str(units) for units in range(10)], id="u",
                       each=col.template(None, "Icons", "{icon}", "20", field="icon")),
        ],
    )
    # The effective drop rate of a party: each member's multiplier times the members.
    party = Table(
        "party_rows", key="size", caption="Party Chance Multiplier", form="table", notes=False,
        columns=[col.number("Number of people", "size", format="%d"), col.plain("Effective droprate", "rate")],
    )
    # Each trait set, the rank it opens at and its traits, each with its picture,
    # numbered across every set in the game's order.
    traits = Table(
        "trait_rows", key="set", caption="Traits", form="table",
        columns=[
            col.plain("Set", "set"),
            col.number("Rank Req.", "rank", format="%d"),
            col.list_of("Description", "traits", col.picture(file="Dungeon Trait {number}.png", id="trait",
                                                             link=False, name="text"), id="description"),
        ],
    )
    keychains = _shop("keychains")
    talents = _shop("talents")
    gear = _shop("gear")
    # Each enhancer stat, under its tier's picture and the wiki's name for the
    # tier: a note's name= on the enhancerTypes table.
    enhancers = Table(
        "enhancer_rows", key="key", caption="Equipment Enhancers", form="table",
        columns=[
            col.picture("Icon", file="DungEnhancer{tier}.png", id="icon", size=34, link=False),
            col.plain("Type", "type_name", id="type", noted=Noted("name", table="enhancerTypes", key="tier")),
            col.amount("Bonus", "low", id="bonus", then=[
                col.amount(field="high", before="-", after="% "), col.name(field="effect_name")]),
        ],
    )
    # One source's passive stats (source=), as the dungeon screen writes them: the
    # bonus by level, which the row's box computes, and its value at the most
    # level the game sells, rounded to a tenth as the screen rounds it.
    passives = Table(
        "passive_rows", key="name", filters=["source"], max_level="max_level", notes=False,
        columns=[
            col.plain("Stat", "name", id="stat"),
            col.per_level("Bonus", "curve", id="bonus", before="+", after=Field("unit")),
            col.amount("{most_head}", "most", before="+", after=Field("unit"), empty=""),
        ],
    )

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """``shop|group=<group>`` draws that group's own table."""
        if function == "shop":
            found = re.match(r"^\|group=(\w+)$", args)
            return (found.group(1), "") if found else ("keychains", args)
        return function, args

    def rank_rows(self) -> list[dict[str, Any]]:
        icons = {int(one["rank"]): SAME.get(one["icon"], one["icon"]) for one in _payload(self.source)["ranks"]}
        most = max(icons, default=0)
        return [{"tens": str(tens), "icons": [{"icon": icons.get(tens + units)} for units in range(10)]}
                for tens in range(0, most + 1, 10)]

    def party_rows(self) -> list[dict[str, Any]]:
        return [one | {"rate": re.sub(r"\.?0+$", "", f"{float(one['size']) * float(one['multiplier']):.4f}")}
                for one in _payload(self.source)["party"]]

    def trait_rows(self) -> list[dict[str, Any]]:
        out, number = [], 0
        for one in _payload(self.source)["traits"]:
            traits = []
            for trait in one["traits"]:
                number += 1
                traits.append({"number": number, "text": trait, "trait_file": f"Dungeon Trait {number}.png"})
            out.append({"set": one["set"], "rank": one["rank"], "traits": traits})
        return out

    def _group(self, group: str) -> list[dict[str, Any]]:
        out, previous = [], None
        for at, one in enumerate(_payload(self.source)["shop"], 1):
            if not one["id"].startswith(GROUPS[group]):
                continue
            kind = "talent" if one["id"].startswith("TalentBook") else "item" if one["id"].startswith(
                "Equipment") else "name"
            out.append({
                "at": str(at), "item_kind": kind, "item": one["item"], "name": one["name"],
                "talent": re.sub(r" Talent$", "", one["name"]), "description": one["description"], "cost": one["cost"],
                "unlock": None if group == "keychains" else (
                    f"Buy {previous}" if one["afterPrevious"] and previous else "None"),
            })
            previous = one["name"]
        return out

    def keychains_rows(self) -> list[dict[str, Any]]:
        return self._group("keychains")

    def talents_rows(self) -> list[dict[str, Any]]:
        return self._group("talents")

    def gear_rows(self) -> list[dict[str, Any]]:
        return self._group("gear")

    def enhancer_rows(self) -> list[dict[str, Any]]:
        return [
            {"key": f"{int(one['tier'])} {one['effect']}", "tier": f"{int(one['tier'])}",
             "type_name": f"Enhancer {int(one['tier'])}", "low": one["range"][0], "high": one["range"][1],
             "effect_name": re.sub(r"^%", "", one["effect"]).strip()}
            for one in _payload(self.source)["enhancers"]
        ]

    def passive_rows(self) -> list[dict[str, Any]]:
        return [
            {"source": one["source"], "max_level": one["maxLevel"], "name": passive["name"],
             "unit": passive["unit"], "curve": passive.get("curve"), "most": passive.get("most"),
             "most_head": f"At Level {int(one['maxLevel'])}" if one["maxLevel"] else "Max Value"}
            for one in _payload(self.source)["passives"] for passive in one["passives"]
        ]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Dungeons`` reads until its tables are drawn from ``_tables``."""
        return _payload(self.source)
