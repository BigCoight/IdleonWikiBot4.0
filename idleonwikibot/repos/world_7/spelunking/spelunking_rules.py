"""SpelunkingRules: Spelunking's constants: character slots, run bonus texts and auto mode."""

from __future__ import annotations

from idleonwikibot.models.world_7.spelunking.spelunking_rules import (
    SpelunkingRules as SpelunkingRulesModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_7.spelunking.spelunking_auto_mode_repo import (
    SpelunkingAutoModeRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_rules_repo import (
    SpelunkingRulesRepo,
)

#: The one row's key: the primary's.
KEY = "spelunking"


class SpelunkingRules(Combined[SpelunkingRulesModel]):
    """Spelunking's constants: character slots, run bonus texts and auto mode. One row, under the primary's key."""

    primary = SpelunkingRulesRepo
    joins = (Join(SpelunkingAutoModeRepo, key=KEY),)
