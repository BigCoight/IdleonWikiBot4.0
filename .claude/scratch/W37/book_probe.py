"""Which existing repositories expose talent books on 1.22, and what each row holds. Reads only."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.dungeons.dungeon_flurbo_shop_repo import DungeonFlurboShopRepo
from idleonwikibot.repos.enemy.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemy.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.item.item_code_grant_repo import ItemCodeGrantRepo
from idleonwikibot.repos.misc.killroy_skull_shop_repo import KillroySkullShopRepo
from idleonwikibot.repos.misc.task_shop_upgrade_repo import TaskShopUpgradeRepo
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.weeklyboss.weekly_boss_shop_repo import WeeklyBossShopRepo

MAIN = Path(r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0")
s = Source.for_version(Version("1.22", MAIN / "generated" / "sections"))


def dump(label: str, rows: list[object]) -> None:
    print(f"== {label}: {len(rows)}")
    for one in rows[:12]:
        print("  ", json.dumps(one, default=str, ensure_ascii=False)[:260])


def model(one: object) -> dict[str, object]:
    return one.model_dump() if hasattr(one, "model_dump") else dict(vars(one))


drops = [(str(t.monster), model(d)) for t in s.repo(MonsterDropRepo).as_list for d in t.drops if "Talent" in str(d.kind)]
dump("monster drops", drops)
tables = []
for t in s.repo(DropTableRepo).as_list:
    for d in getattr(t, "drops", []):
        if "Talent" in str(getattr(d, "kind", "")):
            tables.append((model(t).get("name") or model(t).get("id"), model(d)))
dump("drop tables", tables)
quests = []
for npc in s.repo(NpcRepo).as_list:
    for q in getattr(npc, "quests", []):
        for r in getattr(q, "rewards", []):
            if "Talent" in str(getattr(r, "kind", "")):
                quests.append((str(npc.name), str(getattr(q, "name", "")), model(r)))
dump("quest rewards", quests)
for repo in (DungeonFlurboShopRepo, WeeklyBossShopRepo, TaskShopUpgradeRepo, KillroySkullShopRepo):
    rows = [model(r) for r in s.repo(repo).as_list if "TalentBook" in json.dumps(model(r), default=str)]
    dump(repo.__name__, rows)
code = [(e.item if hasattr(e, "item") else "", model(g)) for e in s.repo(ItemCodeGrantRepo).as_list for g in e.grants if "TalentBook" in json.dumps(model(e), default=str)]
dump("code grants", code)
