"""The ``research_grid_fills`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_7.research.research_grid_fills import RESEARCH_GRID_FILLS
from idleonwikibot.models.world_7.research.research_grid_fills import ResearchGridFills
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class ResearchGridFillsFacts(OneRowFacts[ResearchGridFills]):
    """``research_grid_fills``, published as one row, ``grid``: what Research's grid squares are filled
    with.
    """

    source_fact = RESEARCH_GRID_FILLS
    key = "grid"
    place = Place("Research")
