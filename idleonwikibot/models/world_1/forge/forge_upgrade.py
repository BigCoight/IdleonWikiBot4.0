"""One of the forge's upgrades, as far as the game's tables hold it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class ForgeUpgrade(Model):
    """One entry of `RANDOlist[42]`: an upgrade's maximum level.

    The game clamps `FurnaceLevels[index]` to this value and greys the upgrade
    out once it is reached. The upgrade's name and text are string literals in
    code, not a table, and are not here.
    """

    #: The upgrade's position, as the forge's upgrade tab counts them.
    index: Count
    max_level: Count

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"upgrade {self.index}: max level {self.max_level}"
