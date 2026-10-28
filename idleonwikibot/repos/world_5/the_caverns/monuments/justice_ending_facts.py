"""The Justice monument's end-of-run lines, from the screen's code."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.monuments.justice_endings import (
    JUSTICE_ENDINGS,
)
from idleonwikibot.models.world_5.the_caverns.monuments.justice_ending import (
    JusticeEnding,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The record's keys, in the order a table lists them: no chest, then some.
KINDS = ("none", "chests")


class JusticeEndingFacts(Repository[JusticeEnding]):
    """``_customblocks.justice_endings``, a row per ending keyed by its kind."""
    place = Place("The Caverns", "Monuments")

    def build(self) -> None:
        found = self.fact(JUSTICE_ENDINGS)
        if found is None:
            return
        for kind in KINDS:
            self.add(kind, JusticeEnding(kind=kind, text=found.root[kind]))
