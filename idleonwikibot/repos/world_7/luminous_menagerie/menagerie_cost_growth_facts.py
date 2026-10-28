"""The ``menagerie_cost_growth`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_cost_growth import (
    MENAGERIE_COST_GROWTH,
)
from idleonwikibot.models.world_7.luminous_menagerie.menagerie_cost_growth import (
    MenagerieCostGrowth,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class MenagerieCostGrowthFacts(OneRowFacts[MenagerieCostGrowth]):
    """``menagerie_cost_growth``, published as one row, ``menagerie``: how fast each Menagerie boost's
    cost grows a level.
    """

    source_fact = MENAGERIE_COST_GROWTH
    key = "menagerie"
    place = Place("Luminous Menagerie")
