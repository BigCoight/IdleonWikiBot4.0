"""What the Legend Talents screen fills a talent's ``$`` with."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import Count


class LegendTalentFill(Model):
    """One talent's ``$``, by its index in ``LegendTalents``.

    ``curve`` is the value as a curve of the talent's own level. None where the
    screen writes a number from the player -- the Construction slots' total
    speed, the crystal mobs a day guarantees, the levels another talent gives.
    """

    index: Count
    curve: LevelCurve | None = None
    #: What the screen shows at ``$`` where it reads the player's own state, as its repository declares it.
    shows: str | None = None

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"legend talent {self.index}: {self.curve.render() if self.curve else 'reads the save'}"
