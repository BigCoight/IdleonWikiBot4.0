"""A reward a monument run can give."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class MonumentReward(BonusCurved, WordsInDescription):
    """One reward a monument's run can roll, and the number its bonus uses.

    `HolesInfo[32]` holds ten rewards per monument, monument ``m``'s at
    ``10 * m`` onwards, and `HolesInfo[37]` the number for each at the same
    position, which ``MonumentROGbonuses`` reads: below 30 the bonus is that
    much per level, and from 30 up it approaches that value as a cap. The
    ``|`` in the text is the game's line break and is kept.
    """

    #: Which monument, from 0: 0 Bravery, 1 Justice, 2 Wisdom (`HolesInfo[41]`).
    monument: Count
    #: `HolesInfo[41][monument]`, or `None` past the end of that list.
    monument_name: DisplayText | None
    #: The reward's place among its monument's ten, from 0.
    position: Count
    description: DisplayText
    #: `HolesInfo[37]` at the same position.
    value: Numeric

    class Meta:
        match_on = "position"
        hide = ("position",)

    def render(self) -> str:
        return str(self.description)

    #: A value at or above this decays toward it rather than adding per level.
    DECAYS_FROM: ClassVar[int] = 30

    #: The level a decaying reward is half grown at (``250 + level``).
    DECAY_HALF: ClassVar[int] = 250

    def own_curve(self) -> LevelCurve | None:
        """Its value a level below 30, else ``0.1 × ceil(level ÷ (250 + level) × 10 × value)`` (``MonumentROGbonuses``), drawn without the tenth's rounding."""
        return LevelCurve.decayed(self.value, self.DECAY_HALF) if self.value >= self.DECAYS_FROM else LevelCurve.per_level(self.value)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A reward by its monument's name."""
        return BonusFace(name=self.monument_name, text=text, curve=counted(self.bonus_curve))
