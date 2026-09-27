"""The Hole's five villagers: the EXP each level takes.

The numbers are not in a game table. They come from ``Holes.VillagerExpREQ(t)``,
ported here and checked against the rule's own text by the suite
(``tests/test_wiki_hole_villagers.py``). ``t`` is the villager, 0 to 4 in the
order the camp unlocks them; the rule reads the villager's level and returns
the EXP that level takes to finish.

The game names the villagers only by role (``HolesInfo[20]``: Explorer,
Engineer, Conjuror, Measurer, Librarian). The names the wiki uses are the
wiki's, and live in ``Module:HoleVillagers``.

**Polonai's rule reads the save**, and the part it reads is always on.
From level 13 it multiplies by ``3.4 ** (switch * (level - 12))``, where
``switch = min(1, max(0, floor((100000 + DoOnceREAL) / 100247.3)))``, which is 1
once ``DoOnceREAL`` reaches 247.3. ``DoOnceREAL`` counts the one-time save
updates the game has run, and every load runs them all: the last sets it to
389.1, whatever came before. So the switch is 1 for every account and the
port takes it as 1.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki.data_pages import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source

#: The highest level the data gives the EXP for, for every villager. The rule
#: has no cap; a page shows as many levels as it asks for, up to this.
MOST_LEVEL = 200

#: The rule's curve for each villager but the first, as a function of level.
_CURVES: tuple[Callable[[int], float], ...] = (
    lambda lv: 30 * (10 + 6 * lv**1.8) * 1.57**lv,
    lambda lv: 50 * (10 + 5 * lv**1.7) * 1.4**lv,
    lambda lv: 120 * (30 + 10 * lv**2) * 2**lv,
    lambda lv: 500 * (10 + 5 * lv**1.3) * 1.13**lv,
)

#: How many villagers the rule has a curve for.
VILLAGERS = 1 + len(_CURVES)


def exp_required(villager: int, level: int) -> float:
    """The EXP ``villager`` (from 0) needs to finish ``level``."""
    if villager == 0:
        if level == 1:
            return 5
        # `float ** float` is typed Any; the result is a float.
        return float(
            10
            * (
                (10 + 7 * level**2.1)
                * 2.1**level
                * (1 + 0.75 * max(0, level - 4))
                * 3.4 ** max(0, level - 12)
                - 1.5
            )
        )
    return _CURVES[villager - 1](level)


def villager_rows() -> list[dict[str, Any]]:
    """One entry per villager: ``exp[k]`` is the EXP to go from level k+1 to k+2.

    Published to the nearest whole. The page draws three significant figures
    and a whole-number tooltip, so nothing finer shows.
    """
    return [
        {
            "villager": villager,
            "exp": [round(exp_required(villager, level)) for level in range(1, MOST_LEVEL)],
        }
        for villager in range(VILLAGERS)
    ]


def hole_villagers_data(source: Source, version: str) -> DataPage:
    """The EXP every villager's levels take.

    ``source`` is not read: nothing here is in a game table. It is taken so
    every data page is built the same way.
    """
    del source
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "villagers": VILLAGERS,
            "mostLevel": MOST_LEVEL,
        },
        "villagers": villager_rows(),
    }
    return DataPage(
        title="Module:HoleVillagers/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="HoleVillagers-data.json",
    )
