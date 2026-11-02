"""DreamChallenge."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText


class EquinoxChallenge(Model):
    """One DreamChallenge row."""

    challenge: DisplayText = column(0)
    req: Count = column(1)
    reward: DisplayText = column(2)
    filler: DisplayText = column(3)

    class Meta:
        width = 4

    def term_text(self, slot: int | None) -> str:
        """The words a stat formula's term reads of the row: its ``reward``."""
        return str(self.reward)
