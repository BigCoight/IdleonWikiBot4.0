"""EnemyRules: enemies' constants: damage and drop rules, and the tempest drops."""

from __future__ import annotations

from idleonwikibot.models.enemies.enemy_rules import EnemyRules as EnemyRulesModel
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.enemies.enemy_rules_facts import EnemyRulesFacts
from idleonwikibot.repos.enemies.tempest_drops_facts import TempestDropsFacts

#: The one row's key: the primary's.
KEY = "enemies"


class EnemyRules(Combined[EnemyRulesModel]):
    """Enemies' constants: damage and drop rules, and the tempest drops. One row, under the primary's key."""

    primary = EnemyRulesFacts
    joins = (
        Join(TempestDropsFacts, key=KEY),
    )
