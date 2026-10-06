"""``Module:Mechanics/data.json``: tables of the game's general rules.

- **Drops a kill** (`DropCountFacts`): the drops one kill gives on average, by
  the drop's chance and the drop rate, from the game's ``DropOdds``.
- **Giant monsters** (`GiantMonsterChanceRepo`): the chance a giant spawns, by
  the giants already spawned.
- **The Talent Book Library** (`TalentLibraryVipRepo`): each VIP talent and the
  membership it needs.
- **Character slots** (`CharacterSlotRepo`): the family level each character
  slot opens at, from the first; None for a slot the game does not open.

An article's ``slots|from=<a>|to=<b>`` draws those slots' columns. The keys
the unconverted ``Module:Mechanics`` reads are published beside the declared
tables until nothing reads them.
"""

from __future__ import annotations

import math
import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.misc.character_slot_repo import CharacterSlotRepo
from idleonwikibot.repos.misc.drop_count_facts import DropCountFacts
from idleonwikibot.repos.misc.giant_monster_chance_repo import GiantMonsterChanceRepo
from idleonwikibot.repos.misc.talent_library_vip_repo import TalentLibraryVipRepo


def _drops(source: Source) -> list[dict[str, Any]]:
    by_rate: dict[float, dict[str, Any]] = {}
    for one in source.repo(DropCountFacts).as_list:
        row = by_rate.setdefault(one.drop_rate, {"dropRate": one.drop_rate, "byChance": {}})
        row["byChance"][f"{one.chance:g}"] = one.expected
    return [by_rate[rate] for rate in sorted(by_rate)]


def _payload(source: Source) -> dict[str, Any]:
    return {
        "drops": _drops(source),
        "giants": [{"spawned": one.spawned, "chance": one.chance} for one in source.repo(GiantMonsterChanceRepo).as_list],
        "library": [
            {"talent": " ".join(word.capitalize() for word in str(one.talent_name).split()),
             "membership": one.membership_required}
            for one in source.repo(TalentLibraryVipRepo).as_list
        ],
        "slots": [one.family_level_required for one in source.repo(CharacterSlotRepo).as_list],
    }


class Mechanics(Subject):
    """Drops a kill by drop rate, giant spawn chances, the library's VIP talents and the character slots."""

    drops = Table(
        "drop_rows", key="drop_rate", caption="Drops a Kill by Drop Rate", notes=False,
        columns=[
            col.plain("Drop Rate", "rate"),
            col.amount("A 50% Drop", "half"),
            col.amount("A 100% Drop", "whole"),
        ],
    )
    giants = Table(
        "giant_rows", key="spawned", caption="Spawn Chance", range="spawned", collapsible=True,
        style="min-width:400px;", notes=False,
        columns=[col.number("Spawn Count", "spawned", id="count", format="%d"), col.chance("Spawn Chance", "chance")],
    )
    library = Table(
        "library_rows", key="talent", caption="VIP Bookshelf", notes=False,
        columns=[
            col.template("Talent", "TalentIcon", "{talent}", "Special Talents", "y", id="talent"),
            col.amount("VIP Membership % Required", "membership", after="%", align="center"),
        ],
    )
    # Character slots (from 1): the family level each opens at, and the average
    # character level that is, rounded up. A slot the game does not open is N/A.
    slots = Table(
        "slot_rows", key="key", caption="Character Slot Unlocks", form="table", style="text-align: center;", notes=False,
        columns=[
            col.plain("Character", "what", bold=True),
            col.spread("levels", heads=lambda rows: [str(at) for at in range(1, len(rows[0]["levels"]) + 1)] if rows
                       else [], id="s", each=col.amount(field="value", empty="N/A")),
        ],
    )

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """``slots|from=<a>|to=<b>`` draws those slots' columns."""
        found = re.match(r"^\|from=(\d+)\|to=(\d+)$", args) if function == "slots" else None
        if found:
            first, last = int(found.group(1)), int(found.group(2))
            return "slots", "|columns=what," + ",".join(f"s{slot}" for slot in range(first, last + 1))
        return function, args

    def drop_rows(self) -> list[dict[str, Any]]:
        return [
            {"drop_rate": one["dropRate"],
             "rate": f"{one['dropRate']:.2f}" if one["dropRate"] < 1000 else f"{one['dropRate']:,.0f}",
             "half": one["byChance"].get("0.5"), "whole": one["byChance"].get("1")}
            for one in _drops(self.source)
        ]

    def giant_rows(self) -> list[dict[str, Any]]:
        return list(_payload(self.source)["giants"])

    def library_rows(self) -> list[dict[str, Any]]:
        return list(_payload(self.source)["library"])

    def slot_rows(self) -> list[dict[str, Any]]:
        levels = _payload(self.source)["slots"]
        return [
            {"key": "total", "what": "Total Family Level", "levels": [{"value": level} for level in levels]},
            {"key": "average", "what": "Average Character Level",
             "levels": [{"value": math.ceil(level / (slot - 1)) if level is not None and slot > 1 else None}
                        for slot, level in enumerate(levels, 1)]},
        ]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Mechanics`` reads until its tables are drawn from ``_tables``."""
        return _payload(self.source)
