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


class JusticeEndingFacts(Repository[JusticeEnding]):
    """A row per ending in the code's order, keyed by its kind: ``none`` (no chest collected), then ``chests``."""

    place = Place("The Caverns", "Monuments")

    def build(self) -> None:
        found = self.fact(JUSTICE_ENDINGS)
        if found is not None:
            for kind, text in found.root.items():
                self.add(kind, JusticeEnding(kind=kind, text=text))

    def is_placeholder(self, key: str, value: JusticeEnding) -> bool:
        """None: ``none`` is the game's own word for the ending without a chest, not padding."""
        return False
