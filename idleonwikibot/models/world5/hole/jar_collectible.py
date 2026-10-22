"""One of the collectibles a jar can hold."""

from __future__ import annotations

from idleonwikibot.models.base import column
from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric


class JarCollectible(BonusCurved):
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
    #: Unread: nothing in the game reads the third value, which is `Filler` in all 40
    #: rows.
    unread_value_2: str = column(2, asked=True)
    description: DisplayText = column(3)

    class Meta:
        width = 4
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)

    def own_curve(self) -> LevelCurve | None:
        """``level × HolesInfo[67][t]``'s second field (``Holes2("JarCollectibleBonus")``)."""
        return LevelCurve.per_level(self.bonus_per_level)
