"""A level the Arcade Shop treats on its own past its gold balls, and the counter its price is taken from."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class ArcadeLevelCounter(Model):
    """The ``OptionsListAccount`` counter the buy code takes a level's price from."""

    #: The level the price reaches (the buy code names the level before it).
    level: Count
    counter: Count

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"{self.level}: counter {self.counter}"


