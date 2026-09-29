"""``Module:Clamworks/data.json``: the Clamworks' promotions.

`ClamworksPromotionRepo` holds the bonus each promotion level gives, in the
game's text, marks and all. `ClamworksClassExpRepo` holds the class EXP rule:
each promotion past ``above`` adds ``per`` per cent (``classExp``); the last
bonus's ``}`` is that multiplier, and promotions go on past the game's nine
rows. The Clamworks' upgrades wait for their names,
which the game draws from its own code and `ClamworksUpgradeRepo` does not
hold yet.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.clamworks_class_exp_repo import ClamworksClassExpRepo
from idleonwikibot.repos.world7.clamworks_promotion_repo import ClamworksPromotionRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def clamworks_data(source: Source, version: str) -> DataPage:
    """The Clamworks' promotions."""
    rule = source.repo(ClamworksClassExpRepo).get("clamworks")
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "promotions": [
            {"level": one.index + 1, "text": said(one.bonus)}
            for _key, one in source.repo(ClamworksPromotionRepo).items()
        ],
        "classExp": {"per": rule.per, "above": rule.above} if rule is not None else None,
    }
    return DataPage(
        title="Module:Clamworks/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Clamworks-data.json",
    )
