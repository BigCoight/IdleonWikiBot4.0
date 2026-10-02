"""``Module:WeeklyBattles/data.json``: Weekly Battles' tasks and actions.

- **Tasks** (`WeeklyTaskRepo`): each task's text and requirement, in the game's
  order.
- **Actions** (`WeeklyBossActionRepo`): each action, in the game's order, with its
  type (ATTACK, BUFF, MISC) and text.
- **Bosses** (`WeeklyBossRepo`): each boss's name, health, health growth and
  the tasks it requires, as the letters the game's tasks are known by
  (``a`` is task 0).
- **Shop** (`WeeklyBossShopRepo`): each purchase's section (UI or items), name,
  Trophy cost and the game's text; an item purchase names the item it hands
  out where it hands out one.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.weeklyboss.weekly_boss_action_repo import WeeklyBossActionRepo
from idleonwikibot.repos.weeklyboss.weekly_boss_repo import WeeklyBossRepo
from idleonwikibot.repos.weeklyboss.weekly_boss_shop_repo import WeeklyBossShopRepo
from idleonwikibot.repos.weeklyboss.weekly_task_repo import WeeklyTaskRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def weekly_battles_data(source: Source, version: str) -> DataPage:
    """Weekly Battles' tasks, actions, bosses and shop."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "tasks": [
            {"text": said(one.desc), "requirement": said(one.requirement), "level": one.req_for50}
            for one in source.repo(WeeklyTaskRepo).as_list
        ],
        "actions": [
            {"type": one.action_type.value, "text": said(one.description), "base": one.max,
             "power": one.scaling}
            for one in source.repo(WeeklyBossActionRepo).as_list
        ],
        "bosses": [
            {"name": said(one.name), "health": one.health, "healthMulti": one.health_multiplier,
             "requires": [chr(ord("a") + at) for at in one.task_indices]}
            for one in source.repo(WeeklyBossRepo).as_list
        ],
        "shop": [
            {"section": one.section.value, "name": said(one.name), "cost": one.cost,
             "text": said(one.description),
             "item": source.item_name(str(one.internal_name)) if one.grants_named_item else None}
            for one in source.repo(WeeklyBossShopRepo).as_list
        ],
    }
    return DataPage(
        title="Module:WeeklyBattles/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="WeeklyBattles-data.json",
    )
