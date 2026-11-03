"""DungeonCurrencyMultiplier."""

from __future__ import annotations

from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models._core.types import ItemId


class DungeonCurrencyMultiplier(RuleFormula):
    """A dungeon currency and the rule its dropped amount is multiplied by when picked up; the
    fraction left is rounded up with that chance."""

    item: ItemId
