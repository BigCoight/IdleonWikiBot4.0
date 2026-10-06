"""The Justice monument's end-of-run lines, from the screen's code."""

from __future__ import annotations

from idleonwikibot.facts.world5.hole.justice_endings import JUSTICE_ENDINGS
from idleonwikibot.models.world5.hole.justice_ending import JusticeEnding
from idleonwikibot.repos.base import Repository

FACT = "justice_endings"

#: The record's keys, in the order a table lists them: no chest, then some.
KINDS = ("none", "chests")


class JusticeEndingRepo(Repository[JusticeEnding]):
    """``_customblocks.justice_endings``, a row per ending keyed by its kind."""
    category = "Worlds/5/Hole"

    def build(self) -> None:
        found = self.fact(JUSTICE_ENDINGS)
        if found is None:
            return
        for kind in KINDS:
            self.add(kind, JusticeEnding(kind=kind, text=found.root[kind]))
