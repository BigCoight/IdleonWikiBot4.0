"""WorshipRules: worship's constants: prayer slot levels and the tower defence screen."""

from __future__ import annotations

from idleonwikibot.models.world_3.worship.worship_rules import (
    WorshipRules as WorshipRulesModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_3.worship.worship_enemy_repo import WorshipScreenFacts
from idleonwikibot.repos.world_3.worship.worship_rules_repo import WorshipRulesRepo

#: The one row's key: the primary's.
KEY = "worship"


class WorshipRules(Combined[WorshipRulesModel]):
    """Worship's constants: prayer slot levels and the tower defence screen. One row, under the primary's key."""

    primary = WorshipRulesRepo
    joins = (
        Join(WorshipScreenFacts, key=KEY),
    )
