"""``Module:TalentTab/data.json``: which talents each tab shows, and where."""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
)
from idleonwikibot.repos.talent.talent_tree_repo import TalentTreeRepo


def talent_tab_rows(source: Source) -> list[dict[str, Any]]:
    """Which talents each tab shows, and where.

    **The arrangement is its own table.** A talent sits on up to four tabs and
    the tabs are what a class page asks about, so joining the two in one table
    would repeat every talent's description once per tab it appears on.
    """
    rows: list[dict[str, Any]] = []
    for name, tree in source.repo(TalentTreeRepo).items():
        # The tab holds the talents themselves; this table keeps only the id
        # and the name, because the description belongs on the talent's own row
        # and a tab that repeats it would store it once per tab it appears on.
        for at, one in enumerate(tree.talents):
            rows.append(
                {
                    "tab": name,
                    "tabName": str(name).title(),
                    "special": tree.special,
                    "position": at + 1,
                    "talentId": one.id,
                    "talentName": str(one.name),
                }
            )
    return rows


def talent_tab_data(source: Source, version: str) -> DataPage:
    """Which talents each tab shows, and where."""
    rows = talent_tab_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "tabSlots": len(rows),
            "tabs": len({one["tab"] for one in rows}),
        },
        "tabs": rows,
    }
    return DataPage(
        title="Module:TalentTab/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="TalentTab-data.json",
    )
