"""The ``tiny_cog_roll`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_3.construction.tiny_cog_roll import TINY_COG_ROLL
from idleonwikibot.models.world_3.construction.tiny_cog_roll import TinyCogRoll
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class TinyCogRollFacts(OneRowFacts[TinyCogRoll]):
    """``tiny_cog_roll``, published as one row, ``tiny_cogs``: how a new Tiny Cog's tier and kind are
    rolled.
    """

    source_fact = TINY_COG_ROLL
    key = "tiny_cogs"
    place = Place("Construction")
