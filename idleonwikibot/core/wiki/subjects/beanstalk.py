"""``Module:Beanstalk/data.json``: the golden foods the Beanstalk takes.

- **Foods** (`BeanstalkFoodRepo`): each food in the stalk's order, its golden
  food text with the game's mark ``[`` where the amount goes, whether the
  bonus is a percentage, and the bonus a stack of 10,000, 100,000 and 1
  million adds, from the game's ``GoldFoodBonuses`` with no golden food
  multiplier. The module fills the mark with the range those bonuses span.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.world6.beanstalk_food_repo import BeanstalkFoodRepo

#: Where a golden food's text puts its amount.
AMOUNT = "["


def _foods(source: Source) -> list[dict[str, Any]]:
    out = []
    for one in source.repo(BeanstalkFoodRepo).as_list:
        out.append({
            "food": source.item_name(one.item), "effect": one.effect.strip(),
            "percent": AMOUNT + "%" in one.effect, "stacks": one.stacks, "bonuses": one.bonuses,
        })
    return out


def beanstalk_data(source: Source, version: str) -> DataPage:
    """The Beanstalk's foods and what each stack of one adds."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "foods": _foods(source),
    }
    return DataPage(
        title="Module:Beanstalk/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Beanstalk-data.json",
    )
