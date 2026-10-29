"""AlchemyRules: alchemy's constants: unlock and vial rules, and the level-up gift."""

from __future__ import annotations

from idleonwikibot.models.world_2.alchemy.alchemy_rules import AlchemyGiftBand
from idleonwikibot.models.world_2.alchemy.alchemy_rules import (
    AlchemyRules as AlchemyRulesModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_2.alchemy.alchemy_level_up_gift_facts import (
    AlchemyLevelUpGiftFacts,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_rules_facts_row import AlchemyRulesFacts

#: The one row's key: the primary's.
KEY = "alchemy"


class AlchemyRulesRow(AlchemyRulesModel):
    """A AlchemyRules row joined with AlchemyLevelUpGiftFacts."""

    bands: list[AlchemyGiftBand] | None = None
    while_quest: str | None = None
    also: str | None = None


class AlchemyRules(Combined[AlchemyRulesRow]):
    """Alchemy's constants: unlock and vial rules, and the level-up gift. One row, under the primary's key."""

    row = AlchemyRulesRow

    primary = AlchemyRulesFacts
    joins = (
        Join(AlchemyLevelUpGiftFacts, key=KEY),
    )
