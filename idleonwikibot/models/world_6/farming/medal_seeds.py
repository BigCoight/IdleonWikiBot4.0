"""The Spelunking tunnel whose lore boss opens Farming's Medal seeds."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class MedalSeeds(Model):
    """``min(cap, DoWeHaveLoreN1(tunnel))``: Medal seeds open with ``tunnel``'s lore boss.

    The picker checks the Farming level for the seeds below ``levelled`` only; seed
    ``medal`` it opens on the lore boss alone.
    """

    cap: Count
    tunnel: Count
    levelled: Count | None = None
    medal: Count | None = None

    def render(self) -> str:
        return f"tunnel {self.tunnel}"
