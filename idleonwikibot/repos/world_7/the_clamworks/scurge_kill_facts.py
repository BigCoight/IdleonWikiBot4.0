"""The ``scurge_kill`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_7.the_clamworks.scurge_kill import SCURGE_KILL
from idleonwikibot.models.world_7.the_clamworks.scurge_kill import ScurgeKill
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class ScurgeKillFacts(OneRowFacts[ScurgeKill]):
    """``scurge_kill``, published as one row, ``scurge_kill``: the monster whose kills give Scurge EXP
    once the Scurgeworks is open.
    """

    source_fact = SCURGE_KILL
    key = "scurge_kill"
    place = Place("The Clamworks")
