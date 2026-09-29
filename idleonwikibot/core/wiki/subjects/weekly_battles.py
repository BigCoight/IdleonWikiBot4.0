"""``Module:WeeklyBattles/data.json``: Weekly Battles' tasks and actions.

- **Tasks** (`WeeklyTaskRepo`): each task's text and requirement, in the game's
  order.
- **Actions** (`WeeklyBossActionRepo`): each action, in the game's order, with its
  type (ATTACK, BUFF, MISC) and text.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.weeklyboss.weekly_boss_action_repo import WeeklyBossActionRepo
from idleonwikibot.repos.weeklyboss.weekly_task_repo import WeeklyTaskRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def weekly_battles_data(source: Source, version: str) -> DataPage:
    """Weekly Battles' tasks and actions."""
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
    }
    return DataPage(
        title="Module:WeeklyBattles/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="WeeklyBattles-data.json",
    )
