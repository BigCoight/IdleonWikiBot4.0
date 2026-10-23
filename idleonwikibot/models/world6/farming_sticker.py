"""One farming sticker."""

from __future__ import annotations

from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric


class FarmingSticker(BonusCurved):
    """A sticker of the Sticker Depot, from three `Research` entries by position.

    ``}`` and ``{`` in the description are where the game writes the bonus as a
    multiplier or a number.

    **A sticker belongs to the seed at its own position.** A megacrop grown on a
    plot of seed *t* finds sticker *t*, so the seed is `SeedInfo[t]`'s name.
    """

    #: Position in the three lists, and the seed the sticker belongs to.
    index: Count
    #: `Research[23]`.
    name: DisplayText
    #: `Research[24]`.
    description: DisplayText
    #: `Research[25]`: what one sticker is worth before the game's multipliers.
    value_per_sticker: Numeric
    #: `SeedInfo[index]`'s name, or ``None`` where the stickers outnumber the
    #: seeds.
    seed: DisplayText | None = None

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)

    def own_curve(self) -> LevelCurve | None:
        """This much a sticker."""
        return LevelCurve.per_level(self.value_per_sticker)
