"""CompassRules: the Compass's constants: coin monsters and the Wind Walker's rules."""

from __future__ import annotations

from idleonwikibot.models.world_6.compass.compass_rules import (
    CompassRules as CompassRulesModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_6.compass.compass_rules_repo import CompassRulesRepo
from idleonwikibot.repos.world_6.compass.windwalker_rules_facts import (
    WindwalkerRulesFacts,
)

#: The one row's key: the primary's.
KEY = "compass"


class CompassRules(Combined[CompassRulesModel]):
    """The Compass's constants: coin monsters and the Wind Walker's rules. One row, under the primary's key."""

    primary = CompassRulesRepo
    joins = (
        Join(WindwalkerRulesFacts, key=KEY),
    )
