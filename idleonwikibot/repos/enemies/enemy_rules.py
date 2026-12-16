"""EnemyRules: enemies' constants: damage and drop rules, and the tempest drops."""

from __future__ import annotations

from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.enemies.enemy_rules import EnemyRules as EnemyRulesModel
from idleonwikibot.models.enemies.tempest_drops import DustTypes, GearRule
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.enemy_rules_facts import EnemyRulesFacts
from idleonwikibot.repos.enemies.tempest_drops_facts import TempestDropsFacts

#: The one row's key: the primary's.
KEY = "enemies"


class EnemyRulesRow(EnemyRulesModel):
    """Enemies' constants in one row: damage and drop rules, and the tempest drops."""

    dust_types: DustTypes | None = None
    dust_quantities: list[dict[str, float]] | None = None
    weapons: GearRule | None = None
    rings: GearRule | None = None
    weakness_per: int | None = None
    weakness_modulo: int | None = None
    weapon_chance: Numeric | None = None
    ring_chance: Numeric | None = None
    stone_chance: Numeric | None = None
    novadust_chance: Numeric | None = None
    medallion_base: Numeric | None = None
    medallion_per: int | None = None
    medallion_power: Numeric | None = None
    accuracy_low_divide: Numeric | None = None
    accuracy_high_times: Numeric | None = None


class EnemyRules(Combined[EnemyRulesRow]):
    """Enemies' constants: damage and drop rules, and the tempest drops. One row, under the primary's key."""

    primary = EnemyRulesFacts
    place = Place("Enemies", plumbing=True)
    joins = (
        Join(TempestDropsFacts, key=KEY),
    )
