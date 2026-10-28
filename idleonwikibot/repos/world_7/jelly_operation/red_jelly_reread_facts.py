"""The ``red_jelly_reread`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_7.jelly_operation.red_jelly_reread import RED_JELLY_REREAD
from idleonwikibot.models.world_7.jelly_operation.red_jelly_reread import RedJellyReread
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class RedJellyRereadFacts(OneRowFacts[RedJellyReread]):
    """``red_jelly_reread``, published as one row, ``red_jelly_reread``: how the Red Jellyfish keeps
    days and re-reads the page totals it keeps.
    """

    source_fact = RED_JELLY_REREAD
    key = "red_jelly_reread"
    place = Place("Jelly Operation")
