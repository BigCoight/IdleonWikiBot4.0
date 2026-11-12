"""An observation level's tint as a card draws it."""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.numbers import colour_code
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.world_7.research.observation_colour import ObservationColour


class ObservationColourRow(Shown[ObservationColour]):
    """The tint as a colour code (``#959494``), which the card's swatch and fill are drawn in."""

    level: int
    hex: str

    @classmethod
    def of(cls, one: ObservationColour, source: Source) -> Self:
        return cls(level=one.level, hex=colour_code(one.red, one.green, one.blue))
