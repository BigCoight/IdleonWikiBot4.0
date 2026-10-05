"""The Justice monument's end-of-run lines, from the screen's code."""

from __future__ import annotations

from idleonwikibot.models.world5.hole.justice_ending import JusticeEnding
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "justice_endings"

#: The record's keys, in the order a table lists them: no chest, then some.
KINDS = ("none", "chests")


class JusticeEndingRepo(Repository[JusticeEnding]):
    """``_customblocks.justice_endings``, a row per ending keyed by its kind."""

    sections = (FACTS,)
    category = "Worlds/5/Hole"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for kind in KINDS:
            self.add(kind, JusticeEnding(kind=kind, text=found[kind]))
