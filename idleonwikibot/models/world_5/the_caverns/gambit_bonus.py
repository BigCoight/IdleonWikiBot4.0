"""One of the Gambit's bonuses."""

from __future__ import annotations

from pydantic import field_validator, model_validator

from idleonwikibot.core.extract.game_values import is_entry
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import (
    Count,
    DisplayText,
    Flag,
    MaybeText,
    Numeric,
)
from idleonwikibot.overrides.constants.world_5.the_caverns import GAMBIT_CHOOSABLE_MARK


class GambitBonus(Model, WordsInDescription, KeyedByIndex):
    """A Gambit bonus: what it gives, and whether it grows with the points.

    `HolesInfo[71]`, one ``|``-separated string per bonus:
    ``value|grows|note|description``. ``GambitBonuses`` gives the value times
    ``log10(points)`` where ``grows`` is 1, and the value otherwise; bonus 0 is
    computed from the points alone. The points each bonus needs are
    ``GambitPtsREQ``, a formula in code.
    """

    #: The position in `HolesInfo[71]`, from 0.
    index: Count
    #: Field 0.
    value: Numeric = column(0)
    #: Field 1.
    grows_with_points: Flag = column(1)
    #: Field 2, or `None` where the game writes ``no``.
    note: MaybeText = column(2)
    #: Field 3, without the flag that marks a bonus the player chooses.
    description: DisplayText = column(3)
    #: Whether field 3 carries that flag: a bonus tapped to choose it.
    choosable: Flag = False

    class Meta:
        match_on = "index"
        hide = ("index",)

    @model_validator(mode="before")
    @classmethod
    def _choosable(cls, data: object) -> object:
        """``choosable`` from field 3's flag, read before the flag leaves the description."""
        if is_entry(data) and isinstance(description := data.get("description"), str):
            return {**data, "choosable": cls.flagged(description)}
        return data

    @field_validator("description", mode="before")
    @classmethod
    def _without_flag(cls, value: object) -> object:
        """Field 3 without the choosable flag, which ``choosable`` holds."""
        return value.replace(GAMBIT_CHOOSABLE_MARK, "") if isinstance(value, str) else value

    @staticmethod
    def flagged(text: str) -> bool:
        """Whether a bonus's field 3 carries the choosable flag."""
        return GAMBIT_CHOOSABLE_MARK in text

    def render(self) -> str:
        return str(self.description)


