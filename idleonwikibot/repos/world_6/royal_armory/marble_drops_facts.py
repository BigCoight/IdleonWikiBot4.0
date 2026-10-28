"""The ``marble_drops`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_6.royal_armory.armory_fills import MARBLE_DROPS
from idleonwikibot.models.world_6.royal_armory.armory_fills import MarbleDrops
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class MarbleDropsFacts(OneRowFacts[MarbleDrops]):
    """``marble_drops``, published as one row, ``marbles``: how a kill rolls a Royal Marble.
    """

    source_fact = MARBLE_DROPS
    key = "marbles"
    place = Place("Royal Armory")
