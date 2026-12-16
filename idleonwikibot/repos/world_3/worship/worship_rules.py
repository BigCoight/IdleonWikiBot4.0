"""WorshipRules: worship's constants: prayer slot levels and the tower defence screen."""

from __future__ import annotations

from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_3.worship.worship_rules import (
    WorshipRules as WorshipRulesModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.worship.worship_enemy_repo import WorshipScreenFacts
from idleonwikibot.repos.world_3.worship.worship_rules_repo import WorshipRulesRepo

#: The one row's key: the primary's.
KEY = "worship"


class WorshipRulesRow(WorshipRulesModel):
    """Worship's constants in one row: prayer slot levels and the tower defence screen."""

    sizes: list[str] | None = None
    skull_cap: Count | None = None
    soul_prefix: str | None = None
    soul_from: Count | None = None
    tower_from: Count | None = None


class WorshipRules(Combined[WorshipRulesRow]):
    """Worship's constants: prayer slot levels and the tower defence screen. One row, under the primary's key."""

    primary = WorshipRulesRepo
    place = Place("Worship", plumbing=True)
    joins = (
        Join(WorshipScreenFacts, key=KEY),
    )
