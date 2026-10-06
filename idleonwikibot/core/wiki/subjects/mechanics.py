"""``Module:Mechanics/data.json``: tables of the game's general rules.

- **Drops a kill** (`DropCountFacts`): the drops one kill gives on average, by
  the drop's chance and the drop rate, from the game's ``DropOdds``.
- **Giant monsters** (`GiantMonsterChanceRepo`): the chance a giant spawns, by
  the giants already spawned.
- **The Talent Book Library** (`TalentLibraryVipRepo`): each VIP talent and the
  membership it needs.
- **Character slots** (`CharacterSlotRepo`): the family level each character
  slot opens at, from the first; None for a slot the game does not open.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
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


def mechanics_data(source: Source, version: str) -> DataPage:
    """Drops a kill by drop rate, giant spawn chances and the library's VIP talents."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "drops": _drops(source),
        "giants": [{"spawned": one.spawned, "chance": one.chance} for one in source.repo(GiantMonsterChanceRepo).as_list],
        "library": [
            {"talent": " ".join(word.capitalize() for word in str(one.talent_name).split()),
             "membership": one.membership_required}
            for one in source.repo(TalentLibraryVipRepo).as_list
        ],
        "slots": [one.family_level_required for one in source.repo(CharacterSlotRepo).as_list],
    }
    return DataPage(
        title="Module:Mechanics/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Mechanics-data.json",
    )
