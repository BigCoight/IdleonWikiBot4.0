"""One farming sticker."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class FarmingSticker(BonusCurved, WordsInDescription, KeyedByIndex):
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

    #: This much a sticker.
    level_times: ClassVar[str] = "value_per_sticker"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A sticker grows with each sticker held."""
        return BonusFace(name=str(self.name), text=text, curve=counted(self.bonus_curve, "sticker"))
