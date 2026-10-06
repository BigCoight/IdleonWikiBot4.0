"""``Module:Poppy/data.json``: Poppy's fish pond upgrades and her Tar Pit's.

`PoppyUpgradeRepo` holds twenty upgrades in the order the game lists them: the
pond's twelve, then the Tar Pit's eight. Each keeps the game's text, marks and
all, the amount per level its `{` stands for, and the cost of a level as a
formula on ``L`` (``costFormula``, in the calculator gadget's language), before
the player's discounts: the pond's ``RooCost``, ``cost × growth^L`` and for its
first upgrade ``(1 + L) × cost × growth^L``; the Tar Pit's ``RooCost_T``,
``L + cost × growth^L``.

`PoppyBonusRepo` holds the bonuses the Bonuses upgrade grants in turn, each with its
amount per turn; `MegaRewardFacts` the Megafish the final reset gives, the
last with what its `{` is when first given and how much each reset after adds.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, geometric, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.mega_reward_facts import MegaRewardFacts
from idleonwikibot.repos.world7.poppy_bonus_repo import PoppyBonusRepo
from idleonwikibot.repos.world7.poppy_upgrade_repo import PoppyUpgradeRepo

#: How many of the upgrades are the pond's; the rest are the Tar Pit's.
POND_UPGRADES = 12

#: The ``Owlz`` row of Poppy's first upgrade (``RooCost``'s ``t`` is the row less this).
FIRST_ROW = 9


#: Pond upgrades whose own level cuts every pond price by this percent a level:
#: theirs too, so their formula carries it.
OWN_CUT = {4: 10}


def cost_formula(key: int, cost: float, growth: float) -> str:
    """The cost of the upgrade on ``Owlz`` row ``key`` at level ``L``, before discounts."""
    position = key - FIRST_ROW
    if position >= POND_UPGRADES:
        return check(f"L + {number(cost)} * pow({number(growth)}, L)")
    if position == 0:
        rule = f"(1 + L) * {number(cost)} * pow({number(growth)}, L)"
    else:
        rule = geometric(cost, growth)
    if position in OWN_CUT:
        rule = f"{rule} / (1 + {number(OWN_CUT[position])} * L / 100)"
    return check(rule)


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def bonuses(source: Source) -> list[dict[str, object]]:
    """Each bonus: the label the game draws and what its ``{`` is per turn."""
    return [{"text": said(one.bonus), "amount": one.amount} for one in source.repo(PoppyBonusRepo).as_list]


def megas(source: Source) -> list[dict[str, object]]:
    """Each reward the final reset gives, in order."""
    return [
        {
            "name": said(one.name),
            "text": said(one.description),
            "repeatFirst": one.repeat_first,
            "repeatStep": one.repeat_step,
        }
        for one in source.repo(MegaRewardFacts).as_list
        if one.owner == "poppy"
    ]


def poppy_data(source: Source, version: str) -> DataPage:
    """Poppy's upgrades: the pond's and the Tar Pit's."""
    rows: list[dict[str, Any]] = [
        {
            "key": key,
            "name": said(one.name),
            "text": said(one.description),
            "perLevel": one.bonus_per_level,
            "cost": one.cost,
            "costExponent": one.cost_exponent,
            "costFormula": cost_formula(int(key), float(one.cost), float(one.cost_exponent)),
            "unlock": one.unlock,
        }
        for key, one in source.repo(PoppyUpgradeRepo).items()
    ]
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "bonuses": bonuses(source),
        "megas": megas(source),
        "upgrades": rows[:POND_UPGRADES],
        "tarUpgrades": rows[POND_UPGRADES:],
    }
    return DataPage(
        title="Module:Poppy/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Poppy-data.json",
    )
