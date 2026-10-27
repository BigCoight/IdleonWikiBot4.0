"""MenagerieRules: the Menagerie's constants: max levels, cost growth and ladles."""

from __future__ import annotations

from idleonwikibot.models._core.max_level_rules import MenagerieMaxLevels
from idleonwikibot.repos._core.combined import Combined, Join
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


class MenagerieRules(Combined[MenagerieMaxLevels]):
    """The Menagerie's constants: max levels, cost growth and ladles. One row, under the primary's key."""

    primary = MenagerieMaxLevelsFacts
    joins = (
        Join(MenagerieCostGrowthFacts, key=KEY),
        Join(MenagerieLadlesFacts, key=KEY),
    )
