"""MenagerieRules: the Menagerie's constants: max levels, cost growth and ladles."""

from __future__ import annotations

from idleonwikibot.facts.world7.menagerie_cost_growth import MENAGERIE_COST_GROWTH
from idleonwikibot.facts.world7.menagerie_ladles import MENAGERIE_LADLES
from idleonwikibot.facts.world7.menagerie_max_levels import MENAGERIE_MAX_LEVELS
from idleonwikibot.models._core.max_level_rules import MenagerieMaxLevels
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.published import published

#: The one row's key: the primary's.
KEY = "menagerie_max_levels"


class MenagerieRules(Combined[MenagerieMaxLevels]):
    """The Menagerie's constants: max levels, cost growth and ladles. One row, under the primary's key."""

    primary = published(MENAGERIE_MAX_LEVELS)
    joins = (
        Join(published(MENAGERIE_COST_GROWTH), key=KEY),
        Join(published(MENAGERIE_LADLES), key=KEY),
    )
