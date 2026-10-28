"""The ``weekly_trophies`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_2.weekly_battles.weekly_trophies import WEEKLY_TROPHIES
from idleonwikibot.models.world_2.weekly_battles.weekly_trophies import WeeklyTrophies
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class WeeklyTrophiesFacts(OneRowFacts[WeeklyTrophies]):
    """``weekly_trophies``, published as one row, ``trophies``: how many Trophies each Weekly Battles
    difficulty pays.
    """

    source_fact = WEEKLY_TROPHIES
    key = "trophies"
    place = Place("Weekly Battles")
