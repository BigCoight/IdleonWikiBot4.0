"""``Module:Clamworks/data.json``: the Clamworks' promotions and upgrades.

`ClamworksPromotionRepo` holds the bonus each promotion level gives, in the
game's text, marks and all. `ClamworksClassExpFacts` holds the class EXP rule:
each promotion past ``above`` adds ``per`` per cent (``classExp``); the last
bonus's ``}`` is that multiplier, and promotions go on past the game's nine
rows. `ClamworksUpgradeRepo` holds the upgrades: the name the screen draws,
the game's text, marks and all, the amount a level adds (``perLevel``), and
the cost of a level as a formula on ``L`` and the player's ``promotion`` (a page
input) in the calculator gadget's language (``costFormula``): the game's
``Clam_Cost`` before the Clamworks' own discounts, ``growth^L + 3L + L^2.5`` for
the first upgrade and ``Clam_PearlUpgReq ÷ 5 × growth^L + 2L + L^1.5`` for the
rest, where ``Clam_PearlUpgReq`` is ``20 × (10 + 3 × promotion)^(position − 1)``.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.facts.world7.clamworks_class_exp import CLAMWORKS_CLASS_EXP
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world7.clamworks_promotion_repo import ClamworksPromotionRepo
from idleonwikibot.repos.world7.clamworks_upgrade_repo import ClamworksUpgradeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def cost_formula(position: int, growth: float) -> str:
    """The cost of the upgrade at ``position``'s next level at level ``L``: ``Clam_Cost``."""
    if position == 0:
        return check(f"pow({number(growth)}, L) + 3 * L + pow(L, 2.5)")
    return check(f"4 * pow(10 + 3 * promotion, {number(position - 1)}) * pow({number(growth)}, L)"
                 " + 2 * L + pow(L, 1.5)")


def clamworks_data(source: Source, version: str) -> DataPage:
    """The Clamworks' promotions and upgrades."""
    rule = source.repo(published(CLAMWORKS_CLASS_EXP)).row()
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "promotions": [
            {"level": one.index + 1, "text": said(one.bonus)}
            for _key, one in source.repo(ClamworksPromotionRepo).items()
        ],
        "classExp": {"per": rule.per, "above": rule.above} if rule is not None else None,
        "upgrades": [
            {"index": one.index, "name": said(one.name) if one.name else None, "text": said(one.description),
             "perLevel": one.bonus_per_level, "costFormula": cost_formula(int(one.index), float(one.cost_growth))}
            for _key, one in source.repo(ClamworksUpgradeRepo).items()
        ],
    }
    return DataPage(
        title="Module:Clamworks/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Clamworks-data.json",
    )
