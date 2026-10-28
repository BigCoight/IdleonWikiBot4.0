"""The ``level_up_gift`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_2.alchemy.level_up_gift import LEVEL_UP_GIFT
from idleonwikibot.models.world_2.alchemy.alchemy_rules import AlchemyLevelUpGift
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class AlchemyLevelUpGiftFacts(OneRowFacts[AlchemyLevelUpGift]):
    """``level_up_gift``, published as one row, ``alchemy``: what the Level Up Gift bubble drops, on
    which roll and under which conditions.
    """

    source_fact = LEVEL_UP_GIFT
    key = "alchemy"
    place = Place("Alchemy")
