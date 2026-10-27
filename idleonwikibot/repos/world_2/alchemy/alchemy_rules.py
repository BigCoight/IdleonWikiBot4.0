"""AlchemyRules: alchemy's constants: unlock and vial rules, and the level-up gift."""

from __future__ import annotations

from idleonwikibot.facts.world2.alchemy_rules import ALCHEMY_RULES
from idleonwikibot.facts.world2.level_up_gift import LEVEL_UP_GIFT
from idleonwikibot.models.world_2.alchemy.alchemy_rules import (
    AlchemyRules as AlchemyRulesModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.published import published

#: The one row's key: the primary's.
KEY = "alchemy"


class AlchemyRules(Combined[AlchemyRulesModel]):
    """Alchemy's constants: unlock and vial rules, and the level-up gift. One row, under the primary's key."""

    primary = published(ALCHEMY_RULES)
    joins = (
        Join(published(LEVEL_UP_GIFT), key=KEY),
    )
