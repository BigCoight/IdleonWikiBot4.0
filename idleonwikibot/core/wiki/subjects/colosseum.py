"""``Module:Colosseum/data.json``: each colosseum's waves and its chests' scores.

`ColosseumRepo` holds the waves as the game sends them, a wave being groups of
one monster each; `ColosseumChestRepo` the score each chest needs, run from the
code that spawns it. **A wave's groups are published as the game holds them**:
two groups of one monster are two groups, and a table that shows a monster once
adds them up itself.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.misc.colosseum_chest_repo import ColosseumChestRepo
from idleonwikibot.repos.misc.colosseum_repo import ColosseumRepo


def _colosseums(source: Source) -> list[dict[str, Any]]:
    chests = source.repo(ColosseumChestRepo).as_list
    return [
        {
            "name": name,
            "waves": [
                [{"enemy": source.enemy_name(one.monster), "count": one.quantity} for one in wave]
                for wave in arena.waves
            ],
            "chests": [
                {"chest": one.chest, "order": one.order, "score": one.score}
                for one in chests
                if one.colosseum == name
            ],
        }
        for name, arena in source.repo(ColosseumRepo).items()
    ]


def colosseum_data(source: Source, version: str) -> DataPage:
    """Every colosseum's waves and chests."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "colosseums": _colosseums(source),
    }
    return DataPage(
        title="Module:Colosseum/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Colosseum-data.json",
    )
