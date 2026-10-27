"""What a refinery salt costs to unlock."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class RefineryUnlock(Model):
    """Salt ``salt`` (from 0) unlocks for ``cost`` of the salt before it; the first costs nothing."""

    salt: Count
    cost: Count

    class Meta:
        match_on = "salt"

    def render(self) -> str:
        return f"Refinery{self.salt + 1}: {self.cost}"
