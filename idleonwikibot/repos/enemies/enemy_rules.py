"""EnemyRules: enemies' constants: damage and drop rules, and the tempest drops."""

from __future__ import annotations

from idleonwikibot.facts.enemy.enemy_rules import ENEMY_RULES
from idleonwikibot.facts.misc.tempest_drops import TEMPEST_DROPS
from idleonwikibot.models.enemies.enemy_rules import EnemyRules as EnemyRulesModel
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.published import published

#: The one row's key: the primary's.
KEY = "enemies"


class EnemyRules(Combined[EnemyRulesModel]):
    """Enemies' constants: damage and drop rules, and the tempest drops. One row, under the primary's key."""

    primary = published(ENEMY_RULES)
    joins = (
        Join(published(TEMPEST_DROPS), key=KEY),
    )
