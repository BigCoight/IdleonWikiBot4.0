"""The most an alchemy bubble's bonus counts for where the game uses it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class BubbleCap(Model):
    """A capped read of bubble ``key``'s total, from the ``bubble_caps`` code fact.

    ``most`` is in the bubble's own units (a percent bonus's percent);
    ``shared_with`` names the other totals a capped reduction is shared with
    (``AlchVials.AlchBubbleCost``: a vial's).
    """

    key: str
    most: Numeric
    shared_with: list[str] = []

    def render(self) -> str:
        return f"{self.key}: at most {self.most}"

    class Meta:
        hide = ("key",)
