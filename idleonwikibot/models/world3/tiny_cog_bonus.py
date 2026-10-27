"""What one kind of Tiny Cog gives at one tier."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class TinyCogBonus(Model):
    """A Tiny Cog's kind (its letter's place in ``Number2Letter``) and tier (0 for T1),
    the game's ``ResearchStuff("SmallCogBonus", kind, tier)``, and the board's label for the kind.

    The board shows it as a multiplier, ``1 + bonus / 100``.
    """

    kind: Count
    tier: Count
    bonus: Numeric
    label: str

    class Meta:
        match_on = "key"

    @property
    def key(self) -> str:
        return f"{self.kind}:{self.tier}"

    def render(self) -> str:
        return f"{self.label} T{self.tier + 1}: {self.bonus:g}"
