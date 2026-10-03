"""``Module:BigFish/data.json``: the Big Fish's shop in Doodle Reef, "Advice 4 $".

`BigFishBonusRepo` holds each piece of advice: its name and the game's text, its
bonus mark ``{`` or ``}`` as the game writes it, and the bonus it approaches.
The game's ``Spelunk("BigFishBonuses")`` gives ``level / (HALF + level) * max``;
``}`` marks a multiplier, which the game applies as ``1 + bonus / 100``.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.world7.big_fish_bonus_repo import BigFishBonusRepo

#: The level at which a piece of advice gives half its max: the game's ``100 + level``.
HALF = 100


def big_fish_data(source: Source, version: str) -> DataPage:
    """Each piece of advice the Big Fish sells, in the game's order."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "half": HALF,
        "advice": [
            {"name": str(one.name).replace("_", " "), "text": str(one.description).replace("_", " "),
             "max": one.max_bonus}
            for one in source.repo(BigFishBonusRepo).as_list
        ],
    }
    return DataPage(
        title="Module:BigFish/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="BigFish-data.json",
    )
