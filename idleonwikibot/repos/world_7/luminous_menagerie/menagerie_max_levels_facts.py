"""The ``menagerie_max_levels`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_max_levels import (
    MENAGERIE_MAX_LEVELS,
)
from idleonwikibot.models._core.max_level_rules import MenagerieMaxLevels
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class MenagerieMaxLevelsFacts(OneRowFacts[MenagerieMaxLevels]):
    """``menagerie_max_levels``, published as one row, ``menagerie_max_levels``: the max levels a
    Luminous Menagerie unlock raises.
    """

    source_fact = MENAGERIE_MAX_LEVELS
    key = "menagerie_max_levels"
    place = Place("Luminous Menagerie")
