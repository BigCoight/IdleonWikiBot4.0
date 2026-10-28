"""The ``armory_fills`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_6.royal_armory.armory_fills import ARMORY_FILLS
from idleonwikibot.models.world_6.royal_armory.armory_fills import ArmoryFills
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class ArmoryFillsFacts(OneRowFacts[ArmoryFills]):
    """``armory_fills``, published as one row, ``armory``: what the Royal Armory's upgrade texts are
    filled with.
    """

    source_fact = ARMORY_FILLS
    key = "armory"
    place = Place("Royal Armory")
