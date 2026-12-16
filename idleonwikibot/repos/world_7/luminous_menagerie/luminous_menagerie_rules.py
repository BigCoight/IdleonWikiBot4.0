"""MenagerieRules: the Menagerie's constants: max levels, cost growth and ladles."""

from __future__ import annotations

from idleonwikibot.models._core.max_level_rules import MenagerieMaxLevels
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_7.luminous_menagerie.menagerie_cost_growth import (
    MenagerieCostGrowthGroup,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_cost_growth_facts import (
    MenagerieCostGrowthFacts,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_ladles_facts import (
    MenagerieLadlesFacts,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_max_levels_facts import (
    MenagerieMaxLevelsFacts,
)

#: The one row's key: the primary's.
KEY = "menagerie_max_levels"


class MenagerieRulesRow(MenagerieMaxLevels):
    """The Menagerie's constants in one row: max levels, cost growth and ladles."""

    groups: list[MenagerieCostGrowthGroup] | None = None
    otherwise: Numeric | None = None
    seconds: Numeric | None = None


class MenagerieRules(Combined[MenagerieRulesRow]):
    """The Menagerie's constants: max levels, cost growth and ladles. One row, under the primary's key."""

    primary = MenagerieMaxLevelsFacts
    place = Place("Luminous Menagerie", plumbing=True)
    joins = (
        Join(MenagerieCostGrowthFacts, key=KEY),
        Join(MenagerieLadlesFacts, key=KEY),
    )
