"""``Module:Guilds/data.json``: the guild bonuses.

- **Bonuses** (`GuildBonusRepo`): each bonus in the game's order, with its text,
  its growth (the game's function and two coefficients), highest level, the
  bonus and level it needs first (by name), and its GP cost and increase.
- **Tasks** (`GuildTaskRepo`): each task's name, objective and the guild points
  it pays, in the game's order. **A weekly task pays 30 GP, a daily one 10**:
  that is how the game's list tells them apart, and ``kind`` says which. The
  list's ``Filler`` rows are no task and are left out.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.guild_bonus_repo import GuildBonusRepo
from idleonwikibot.repos.world3.guild_task_repo import GuildTaskRepo

#: The guild points a weekly task pays; a daily one pays less.
WEEKLY_GP = 30

#: The name the game gives a row of its task list that is no task.
FILLER = "Filler"


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def guilds_data(source: Source, version: str) -> DataPage:
    """The guild bonuses and tasks."""
    bonuses = source.repo(GuildBonusRepo).as_list
    names = [said(one.name) for one in bonuses]
    out: list[dict[str, Any]] = []
    for one in bonuses:
        scaling = one.scaling
        out.append(
            {
                "name": said(one.name),
                "text": said(one.bonus),
                "x1": scaling.x1 if scaling is not None else None,
                "x2": scaling.x2 if scaling is not None else None,
                "form": scaling.func if scaling is not None else None,
                "maxLevel": one.max_level,
                # A bonus needing level 0 of another needs nothing.
                "needs": names[one.req_index]
                if one.req_level > 0 and one.req_index < len(names)
                else None,
                "needsLevel": one.req_level,
                "baseCost": one.gp_base_cost,
                "costIncrease": one.gp_increase,
            }
        )
    tasks = [
        {"name": said(one.name), "objective": one.quantity, "gp": one.guild_points,
         "kind": "weekly" if one.guild_points >= WEEKLY_GP else "daily"}
        for one in source.repo(GuildTaskRepo).as_list
        if said(one.name) != FILLER
    ]
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "bonuses": out,
        "tasks": tasks,
    }
    return DataPage(
        title="Module:Guilds/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Guilds-data.json",
    )
