"""One of the harp's strings."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class HarpString(Model):
    """A harp string: what a strum does, and what each of its levels adds.

    `HolesInfo[45]` holds both texts in one string, the strum's effect then
    ``_@_LV_bonus:_`` then the level bonus; they are split at that mark, which
    is the game's own label. `HolesInfo[47]` is the level bonus per level
    (``HarpStringLVbonus``: it times the string's level). A string the game has
    not made carries placeholder text and a level bonus of 0.

    **The string's letter and name are not text in the game**: both are glyphs
    of a symbol font.
    """

    #: The position in `HolesInfo[45]`, from 0.
    index: Count
    strum_effect: DisplayText
    level_bonus: DisplayText
    #: `HolesInfo[47]`.
    level_bonus_per_level: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.strum_effect)
