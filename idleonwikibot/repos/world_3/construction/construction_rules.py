"""ConstructionRules: Construction's constants: cog shelves and builds, and the refinery's power caps."""

from __future__ import annotations

from idleonwikibot.models.world_3.construction.construction_rules import (
    ConstructionRules as ConstructionRulesModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.construction.construction_rules_repo import (
    ConstructionRulesRepo,
)
from idleonwikibot.repos.world_3.construction.refinery_rules_repo import RefineryRulesRepo

#: The one row's key: the primary's.
KEY = "construction"


class ConstructionRulesRow(ConstructionRulesModel):
    """Construction's constants in one row: cog shelves and builds, and the refinery's power caps."""

    power_caps: list[float] | None = None


class ConstructionRules(Combined[ConstructionRulesRow]):
    """Construction's constants: cog shelves and builds, and the refinery's power caps. One row, under the primary's key."""

    primary = ConstructionRulesRepo
    place = Place("Construction", plumbing=True)
    joins = (Join(RefineryRulesRepo, key=KEY),)
