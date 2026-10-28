"""The ``kill_time`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_4.breeding.kill_time import KILL_TIME
from idleonwikibot.models.world_4.breeding.kill_time import KillTime
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class KillTimeFacts(OneRowFacts[KillTime]):
    """``kill_time``, published as one row, ``kills``: kills that hand time to another screen through
    an enhanced talent, and what that screen spends it on.
    """

    source_fact = KILL_TIME
    key = "kills"
    place = Place("Breeding")
