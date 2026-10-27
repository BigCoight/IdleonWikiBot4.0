"""One shiny level of a pet."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class BreedingShinyLevel(Model):
    """The days of shiny progress a pet must pass to reach ``level``."""

    level: Count
    #: ``Breeding("SpecialPassives", "REQ")`` at the level below. The game
    #: raises the level once the days are **more than** this.
    days_exceeded: Numeric

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"level {self.level}: > {self.days_exceeded:g} days"
