"""CompassRules: the Compass's constants: coin monsters and the Wind Walker's rules."""

from __future__ import annotations

from idleonwikibot.facts.misc.windwalker_rules import WINDWALKER_RULES
from idleonwikibot.models.misc.compass_rules import CompassRules as CompassRulesModel
from idleonwikibot.repos.combined import Combined, Join
from idleonwikibot.repos.misc.compass_rules_repo import CompassRulesRepo
from idleonwikibot.repos.published import published

#: The one row's key: the primary's.
KEY = "compass"


class CompassRules(Combined[CompassRulesModel]):
    """The Compass's constants: coin monsters and the Wind Walker's rules. One row, under the primary's key."""

    primary = CompassRulesRepo
    joins = (
        Join(published(WINDWALKER_RULES), key=KEY),
    )
