"""``Module:Minigames/data.json``: the Hoops and Darts minigames' upgrades.

`MinigameUpgradeRepo` holds each minigame's upgrades in the game's order, as
its upgrade screen lists them: the game's text, marks and all. The screen fills
``{`` with the upgrade's level, and Darts' ``}`` with ``1 + level ÷ 100``.

Each upgrade's cost is a formula on ``L`` in the calculator gadget's language
(``costFormula``): the game's ``HoopsUpgCost`` and ``DartsUpgCost``, a whole
number of points that grows by one every so many levels. The names the wiki
gives the upgrades (DMG, COIN, ...) are not the game's and live on
``Data:Minigames Notes``.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.misc.minigame_upgrade_repo import MinigameUpgradeRepo

#: Each upgrade's price as ``HoopsUpgCost`` and ``DartsUpgCost`` write it: a
#: start and how many levels add one point, by minigame and upgrade; an upgrade
#: not named takes the minigame's ``None`` entry.
PRICES: dict[str, dict[int | None, tuple[float, float]]] = {
    "Hoops": {2: (3, 8), None: (1, 20)},
    "Darts": {1: (3, 0.25), 3: (5, 0.05), None: (2, 12)},
}


def cost_formula(minigame: str, index: int) -> str:
    """The cost of upgrade ``index``'s next level at level ``L``: ``floor(start + L ÷ per)``."""
    prices = PRICES[minigame]
    start, per = prices.get(index, prices[None])
    return check(f"floor({number(start)} + L / {number(per)})")


def _upgrades(source: Source, minigame: str) -> list[dict[str, Any]]:
    return [
        {"index": int(one.index), "text": str(one.text).replace("_", " "),
         "costFormula": cost_formula(minigame, int(one.index))}
        for _key, one in source.repo(MinigameUpgradeRepo).items()
        if one.minigame == minigame
    ]


def minigames_data(source: Source, version: str) -> DataPage:
    """The Hoops and Darts upgrades."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "hoops": _upgrades(source, "Hoops"),
        "darts": _upgrades(source, "Darts"),
    }
    return DataPage(
        title="Module:Minigames/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Minigames-data.json",
    )
