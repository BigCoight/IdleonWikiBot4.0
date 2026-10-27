"""What the bubble screen fills a cauldron bubble's ``$`` with."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class AlchemyBubbleFill(Model):
    """One bubble's ``$``, by its cauldron (0 Power ... 3 Kazam) and position, both from 0.

    ``text`` is the fixed words the screen writes there (the tools a TOOLS
    bubble boosts). None where the screen writes a number read from the player
    -- their HP, speed, MP, the cauldrons' totals -- which a page cannot fill.
    """

    cauldron: Count
    position: Count
    text: str | None = None

    def render(self) -> str:
        return f"bubble {self.cauldron}:{self.position}: {self.text or 'reads the player'}"

    class Meta:
        hide = ("position",)
