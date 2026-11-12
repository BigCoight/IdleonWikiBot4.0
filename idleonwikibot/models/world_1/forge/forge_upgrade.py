"""One of the forge's upgrades, as far as the game's tables hold it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class ForgeUpgrade(Model):
    """One entry of `RANDOlist[42]`: an upgrade's maximum level, and its words.

    The game clamps `FurnaceLevels[index]` to this value and greys the upgrade
    out once it is reached. The name and text are string literals the forge
    screen pushes (the `forge_upgrade_texts` fact), not a table.
    """

    #: The upgrade's position, as the forge's upgrade tab counts them.
    index: Count
    max_level: Count
    #: Empty where the build's forge screen pushes no text for the upgrade.
    name: DisplayText = ""
    description: DisplayText = ""

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"upgrade {self.index} ({self.name}): max level {self.max_level}"
