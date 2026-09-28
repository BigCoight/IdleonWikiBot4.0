"""``Module:Talent/data.json``: every talent, one row each, keyed by id."""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    name_key,
    scaling,
)
from idleonwikibot.repos.talent.talent_repo import TalentRepo


def _talent_said(text: object) -> str:
    """One of the game's talent strings as a template call can carry it.

    Three substitutions, and each is forced rather than chosen. The underscore
    is the game's space. **The pipe is the game's line break and cannot survive
    a template call**, where it would start a new parameter and silently take
    the rest of the sentence with it. And ``{`` and ``}`` are left exactly
    alone: here they are the two value slots, which is the opposite of what
    they mean in a companion's text, where the number is already written and
    the brace stands for a plus.
    """
    return str(text).replace("_", " ").replace("|", "<br/>")


def talent_rows(source: Source) -> list[dict[str, Any]]:
    """Every talent the game defines, by the id it indexes them with.

    **Keyed by id and not by name.** 680 rows carry 390 distinct names, and the
    same talent appears on as many as four class tabs; a table keyed by name
    would lose rows and join the wrong ones together.
    """
    rows: list[dict[str, Any]] = []
    for _key, one in source.repo(TalentRepo).items():
        first = scaling(one.detail.first)
        second = scaling(one.detail.second)
        active = one.active
        rows.append(
            {
                "id": one.id,
                "name": str(one.name),
                "nameKey": name_key(str(one.name)),
                "description": _talent_said(one.detail.description),
                "bonus": _talent_said(one.detail.bonus),
                "form1": first["form"],
                "x1": first["x1"],
                "x2": first["x2"],
                "form2": second["form"],
                "y1": second["x1"],
                "y2": second["x2"],
                "cooldown": active.cooldown if active else None,
                "actionTime": active.cast_time if active else None,
                "manaCost": active.mana_cost if active else None,
                "enhancement": _talent_said(one.enhancement),
            }
        )
    rows.sort(key=lambda row: row["id"])
    return rows


def talent_data(source: Source, version: str) -> DataPage:
    """The talents themselves, one row each.

    **The arrangement is a separate page.** A talent and the tabs that show it
    are two tables and two things a reader asks about; keeping them apart means
    a build that only moves a talent between tabs leaves this page untouched.
    """
    rows = talent_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "talents": len(rows),
        },
        "talents": rows,
    }
    return DataPage(
        title="Module:Talent/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Talent-data.json",
    )
