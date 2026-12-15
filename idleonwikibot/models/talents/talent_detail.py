"""The talent table's own row."""

from __future__ import annotations

from typing import ClassVar, Self

from pydantic import model_validator

from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.types import DisplayText

#: What the game writes in the second scaling's slot when there is no second
#: scaling. Not a function: the wiki omits `form2` on exactly these.
NO_FORMULA = "txt"


class TalentDetail(BonusCurved):
    """One talent as the talent table itself has it, keyed by the game's id.

    The name comes from ``TalentIconNames`` rather than ``TalentNamesLANG``: the
    latter is the translation table, whose first entry is French. Both are 680
    long and in the same order, which is the order the icons are numbered in.

    Three tables describe a talent and this is one of them. `Talent` carries all
    three on one row; this is what to read when the talent table alone is what
    is wanted.

    **A talent has two scalings and only its description was read.**
    ``TalentDescriptions`` gives each one four parallel lists, and the second is
    ``[x1, x2, form1, y1, y2, form2]`` -- what the description means by *(Table
    1)* and *(Table 2)*. Checked against the wiki's own hand-written parameters
    for a whole class, **63 of 63 agree**: every parameter of all fifteen
    Barbarian talents. Without them a talent said what it did and never by how
    much.
    """

    #: The number the game uses everywhere, and the number in `UISkillIcon<n>.png`.
    id: int
    #: **Spelled, not derived.** Title-casing the game's `FIST_OF_RAGE` gives
    #: `Fist Of Rage` and the wiki writes `Fist of Rage`; the template makes a
    #: filename out of this, so the two are different images. The repository
    #: title-cases and then corrects from
    #: `overrides/wiki/talent_names.toml`, and the field must not re-derive
    #: it -- a validator that title-cased here would undo every correction.
    name: str
    description: DisplayText = ""
    bonus: DisplayText = ""
    #: Whether the game gives the talent a description: a number it has not filled holds its blank
    #: (``_``) there, as in ``TalentIconNames``, or a placeholder name with no description. Set from
    #: ``description`` as the row is made.
    real: bool = False

    #: How the description's *(Table 1)* grows.
    first: Scaling | None = None
    #: *(Table 2)*, where there is one. **None rather than a scaling by
    #: nothing**: the game writes `_` for the numbers and `txt` for the
    #: function, and a nought here would read as a talent that scales and does
    #: not move.
    second: Scaling | None = None

    class Meta:
        match_on = "name"
        #: The talent's own row already says both, one level up, and `Talent`
        #: takes its `name` from here rather than re-deriving it. Written twice
        #: a changelog reads `Detail -> Name | Castle Convene` under a heading
        #: that says `Castle Convene`, and `Detail -> Id | 228 | 229` beside
        #: `Id | 228 | 229`. The id is how the row is addressed either way.
        hide = ("id", "name")
        # Keyed by the talent's number, and the game gives it a name. 680 rows
        # were headed `225` over a row reading `Castle Convene`.
        title = "name"

    @model_validator(mode="after")
    def _real_where_described(self) -> Self:
        """A talent is real where the game gives it a description; its blank reads as none."""
        self.real = bool(self.description)
        return self

    def render(self) -> str:
        return self.name

    #: What the text's ``}`` is at each level: the second scaling.
    second_curve: LevelCurve | None = None

    #: The first scaling, what the text's ``{`` is.
    scaled_by: ClassVar[str] = "first"

    def other_curves(self) -> dict[str, LevelCurve | None]:
        """The curves of the row's other marks, by field."""
        return {
            "second_curve": LevelCurve.of(self.second),
        }
