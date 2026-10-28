"""The ``orion_fills`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_1.orion.orion_fills import ORION_FILLS
from idleonwikibot.models.world_1.orion.orion_fills import OrionFills
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class OrionFillsFacts(OneRowFacts[OrionFills]):
    """``orion_fills``, published as one row, ``orion``: what Orion's upgrade texts are filled with.
    """

    source_fact = ORION_FILLS
    key = "orion"
    place = Place("Orion")
