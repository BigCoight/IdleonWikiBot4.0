"""The ``bell_method_odds`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.the_bell.bell_method_odds import (
    BELL_METHOD_ODDS,
    BellMethodOddsRecord,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class BellMethodOddsRecordFacts(OneRowFacts[BellMethodOddsRecord]):
    """``bell_method_odds``, published as one row, ``odds``: the Bell's chance, on a clean, to unlock a
    new improvement method.
    """

    source_fact = BELL_METHOD_ODDS
    key = "odds"
    place = Place("The Caverns", "The Bell")
