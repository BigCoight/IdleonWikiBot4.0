"""A ring of the Throwy Darts board, and what landing in it scores."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class DartsRing(Model):
    """One ring of the board, counted from the edge in, and what landing in it scores."""

    #: From 0, the outermost.
    ring: Count
    #: The points the board's label shows.
    points: Numeric
    #: The scoring hits after which a dart landing here is a miss; None where
    #: it always scores.
    misses_after_hits: Count | None = None

    class Meta:
        match_on = "ring"

    def render(self) -> str:
        return f"ring {self.ring}: +{self.points}"
