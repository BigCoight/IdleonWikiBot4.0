"""``Module:Orion/data.json``: Orion's feather upgrades.

`OrionUpgradeRepo` holds the nine upgrades in the order the game lists them,
each with the feathers it needs to unlock and the game's text, marks and all,
and the cost of a level as a formula on ``L`` (``costFormula``, in the
calculator gadget's language): the game's ``OwlCost`` before the player's
discounts, ``cost × growth^L``, and for the first upgrade ``cost × L ×
max(1.05, growth)^L``.

`OrionBonusRepo` holds the bonuses the Bonuses upgrade grants in turn, each with its
amount per turn; `MegaRewardFacts` the Megafeathers the final reset gives, the
last with what its `{` is when first given and how much each reset after adds.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.cost_formula import check, geometric, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.facts.world7.orion_fills import ORION_FILLS
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world7.mega_reward_facts import MegaRewardFacts
from idleonwikibot.repos.world7.orion_bonus_repo import OrionBonusRepo
from idleonwikibot.repos.world7.orion_upgrade_repo import OrionUpgradeRepo

#: ``OwlCost`` holds the first upgrade's growth at least this, and prices it by
#: the level as well.
FIRST_GROWTH_FLOOR = 1.05

#: Upgrades whose own level cuts every price ``OwlCost`` gives, by this percent a
#: level: theirs too, so their formula carries it. Another upgrade's price is
#: given before them, as before the player's other discounts.
OWN_CUT = {3: 10, 7: 20}


def cost_formula(key: int, cost: float, growth: float) -> str:
    """The cost of upgrade ``key``'s next level at level ``L``, before discounts: ``OwlCost``."""
    if key == 0:
        rule = f"{number(cost)} * L * pow({number(max(FIRST_GROWTH_FLOOR, growth))}, L)"
    else:
        rule = geometric(cost, growth)
    if key in OWN_CUT:
        rule = f"{rule} / (1 + {number(OWN_CUT[key])} * L / 100)"
    return check(rule)


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def bonuses(source: Source) -> list[dict[str, object]]:
    """Each bonus: the label the game draws and what its ``{`` is per turn."""
    return [{"text": said(one.bonus), "amount": one.amount} for one in source.repo(OrionBonusRepo).as_list]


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
        if one.owner == "orion"
    ]


def orion_data(source: Source, version: str) -> DataPage:
    """Orion's upgrades."""
    fills = source.repo(published(ORION_FILLS)).row()
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "bonuses": bonuses(source),
        "megas": megas(source),
        "discountPerLevel": fills.discount_per_level if fills else None,
        "restartBase": fills.restart_base if fills else None,
        "upgrades": [
            {
                "key": key,
                "name": said(one.name),
                "text": said(one.description),
                "perLevel": one.bonus_per_level,
                "fillPerLevel": fills.per_level[int(key)] if fills and int(key) < len(fills.per_level) else None,
                "cost": one.cost,
                "costExponent": one.cost_exponent,
                "costFormula": cost_formula(int(key), float(one.cost), float(one.cost_exponent)),
                "unlock": one.unlock,
            }
            for key, one in source.repo(OrionUpgradeRepo).items()
        ],
    }
    return DataPage(
        title="Module:Orion/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Orion-data.json",
    )
