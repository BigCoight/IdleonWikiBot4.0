"""The ``tournament_raid_names`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.account.tournament.tournament_raid_names import (
    TOURNAMENT_RAID_NAMES,
    TournamentRaidNamesRecord,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class TournamentRaidNamesRecordFacts(OneRowFacts[TournamentRaidNamesRecord]):
    """``tournament_raid_names``, published as one row, ``raids``: the tournament raids' names and
    difficulty labels.
    """

    source_fact = TOURNAMENT_RAID_NAMES
    key = "raids"
    place = Place("Tournament")
