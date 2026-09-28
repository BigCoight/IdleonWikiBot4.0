"""One of the collectibles a jar can hold."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric


class JarCollectible(Model):
    """A collectible: its name, what it does, and what each copy adds.

    `HolesInfo[67]`, one ``|``-separated string per collectible:
    ``NAME|value|Filler|description``. ``JarCollectibleBonus`` is the count
    held times the value (times a Legend bonus). ``{`` in the description is
    where the game writes the bonus.
    """

    #: The position in `HolesInfo[67]`, from 0.
    index: Count
    name: DisplayText = column(0)
    bonus_per_level: Numeric = column(1)
    #: ``Filler`` on every row today, and read by nothing.
    x1: str = column(2)
    description: DisplayText = column(3)

    class Meta:
        width = 4
        match_on = "index"

    def render(self) -> str:
        return str(self.name)
