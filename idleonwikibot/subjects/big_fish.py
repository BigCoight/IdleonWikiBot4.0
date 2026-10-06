"""``Module:BigFish/data.json``: the Big Fish's shop in Doodle Reef, "Advice 4 $".

`BigFishBonusRepo` holds each piece of advice: its name and the game's text, its
bonus mark ``{`` or ``}`` as the game writes it, the bonus it approaches, and its
curve (`BigFishBonus.bonus_curve`, the game's ``Spelunk("BigFishBonuses")``,
``level / (HALF + level) * max``); ``}`` marks a multiplier, which the game
applies as ``1 + bonus / 100``.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.world7.big_fish_bonus import BigFishBonus
from idleonwikibot.repos.world7.big_fish_bonus_repo import BigFishBonusRepo

#: The level at which a piece of advice gives half its max, as its repository row holds it.
HALF = BigFishBonus.HALF


def big_fish_data(source: Source, version: str) -> DataPage:
    """Each piece of advice the Big Fish sells, in the game's order."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "half": HALF,
        "advice": [
            {"name": str(one.name).replace("_", " "), "text": str(one.description).replace("_", " "),
             "max": one.max_bonus,
             **({"curve": drawn} if one.bonus_curve is not None
                and (drawn := fitted_curve(one.bonus_curve)) is not None else {})}
            for one in source.repo(BigFishBonusRepo).as_list
        ],
    }
    return DataPage(
        title="Module:BigFish/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="BigFish-data.json",
    )
