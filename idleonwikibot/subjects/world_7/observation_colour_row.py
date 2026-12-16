"""An observation level's tint as a card draws it."""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.numbers import and_beyond, colour_code
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.world_7.research.observation_colour import ObservationColour


class ObservationColourRow(Shown[ObservationColour]):
    """The tint as a colour code (``#959494``), which the card's swatch is drawn in, and the level as
    the card names it: the last as ``26+``, its colour kept past it."""

    level: int
    shown_level: str
    hex: str

    @classmethod
    def of(cls, one: ObservationColour, source: Source, **given: object) -> Self:
        return cls(level=one.level, shown_level=and_beyond(one.level, one.settled), hex=colour_code(one.red, one.green, one.blue))
