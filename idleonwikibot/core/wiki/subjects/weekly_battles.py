"""``Module:WeeklyBattles/data.json``: Weekly Battles' tasks and actions.

- **Tasks** (`WeeklyTaskRepo`): each task's text and requirement, in the game's
  order.
- **Actions** (`WeeklyBossActionRepo`): each action, in the game's order, with its
  type (ATTACK, BUFF, MISC) and text.
- **Bosses** (`WeeklyBossRepo`): each boss's name, health, health growth and
  the tasks it requires, by their place in ``tasks`` (from 0).
- **Shop** (`WeeklyBossShopRepo`): each purchase's section (UI or items), name,
  Trophy cost and the game's text; an item purchase names the item it hands
  out where it hands out one.
- **Picks** (`WeeklyShopPickFacts`): for a purchase the week picks (Gold Food,
  Statues), each progress level: the map whose portal reaches it, and every
  item it can be with its chance.
- **Trophies** (`WeeklyTrophiesFacts`): the Trophies each difficulty pays, the
  Equinox clouds' bonuses at 0, and the clouds that add to it.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.facts.weeklyboss.weekly_trophies import WEEKLY_TROPHIES
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.equinox.equinox_challenge_repo import EquinoxChallengeRepo
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.published import published
from idleonwikibot.repos.weeklyboss.weekly_boss_action_repo import WeeklyBossActionRepo
from idleonwikibot.repos.weeklyboss.weekly_boss_repo import WeeklyBossRepo
from idleonwikibot.repos.weeklyboss.weekly_boss_shop_repo import WeeklyBossShopRepo
from idleonwikibot.repos.weeklyboss.weekly_shop_pick_facts import WeeklyShopPickFacts
from idleonwikibot.repos.weeklyboss.weekly_task_repo import WeeklyTaskRepo

#: The text the game gives a shop entry it has none for.
FILLER = "filler"


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _picks(source: Source) -> dict[str, list[dict[str, Any]]]:
    maps = source.repo(MapNameRepo).as_list
    out: dict[str, list[dict[str, Any]]] = {}
    for one in source.repo(WeeklyShopPickFacts).as_list:
        levels = out.setdefault(one.prefix, [])
        if not levels or levels[-1]["level"] != one.level:
            place = maps[one.map].name if one.map is not None and one.map < len(maps) else None
            levels.append({"level": one.level, "map": said(place) if place is not None else None, "items": []})
        levels[-1]["items"].append({"item": source.item_name(one.item), "chance": one.chance})
    return out


def _trophies(source: Source) -> dict[str, Any] | None:
    found = source.repo(published(WEEKLY_TROPHIES)).row()
    if found is None:
        return None
    clouds = source.repo(EquinoxChallengeRepo).as_list
    return {
        "perDifficulty": [found.at(at) for at in range(1, found.difficulties + 1)],
        "clouds": [{"challenge": said(clouds[at].challenge), "reward": said(clouds[at].reward)}
                   for at in found.clouds if at < len(clouds)],
    }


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
             "requires": list(one.task_indices)}
            for one in source.repo(WeeklyBossRepo).as_list
        ],
        "shop": [
            {"section": one.section.value, "name": said(one.name), "cost": one.cost,
             "internal": str(one.internal_name),
             # A skin's text is the game's ``filler``: no text.
             "text": None if said(one.description).lower() == FILLER else said(one.description),
             "item": source.item_name(str(one.internal_name)) if one.grants_named_item else None}
            for one in source.repo(WeeklyBossShopRepo).as_list
        ],
        "picks": _picks(source),
        "trophies": _trophies(source),
    }
    return DataPage(
        title="Module:WeeklyBattles/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="WeeklyBattles-data.json",
    )
