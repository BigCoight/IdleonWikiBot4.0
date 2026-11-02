"""One of the harp's strings."""

from __future__ import annotations

from collections.abc import Mapping
from typing import ClassVar

from pydantic import model_validator

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import KeyedByIndex
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class HarpString(Model, KeyedByIndex):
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

    #: The game's label between the strum's effect and the level bonus in one string.
    LEVEL_BONUS: ClassVar[str] = "_@_LV_bonus:_"

    @model_validator(mode="before")
    @classmethod
    def _split(cls, written: Mapping[str, object]) -> dict[str, object]:
        """``text``, the string as it ships, split at :attr:`LEVEL_BONUS` into the two texts.

        Raises:
            ValueError: If the text has no label: split anywhere else, part of the strum's effect would read as
                the level bonus.
        """
        fields = {key: value for key, value in written.items() if key != "text"}
        if "text" not in written:
            return fields
        strum, label, bonus = str(written["text"]).partition(cls.LEVEL_BONUS)
        if not label:
            raise ValueError(f"{written['text']!r} has no {cls.LEVEL_BONUS!r} between the strum's effect and the level bonus")
        return {**fields, "strum_effect": strum, "level_bonus": bonus}

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.strum_effect)

    def term_text(self, slot: int | None) -> str:
        """The words a stat formula's term reads of the row: its ``level_bonus``."""
        return str(self.level_bonus)
