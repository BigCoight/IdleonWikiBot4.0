"""The ``medal_seeds`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_6.farming.medal_seeds import MEDAL_SEEDS
from idleonwikibot.models.world_6.farming.medal_seeds import MedalSeeds
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class MedalSeedsFacts(OneRowFacts[MedalSeeds]):
    """``medal_seeds``, published as one row, ``medal_seeds``: the Spelunking tunnel whose lore boss
    opens Farming's Medal seeds.
    """

    source_fact = MEDAL_SEEDS
    key = "medal_seeds"
    place = Place("Farming")
