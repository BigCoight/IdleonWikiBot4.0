"""Achievements."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, without_marks
from idleonwikibot.models._core.term_row import KeyedByIndex
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class Achievement(Model, KeyedByIndex):
    """One achievement.

    The row does not say which world it belongs to -- the game groups them in
    fixed-size blocks and the position implies it, so the repository works it out.
    """

    #: The row's place in `RegAchieves`, the number the game's formulas read it
    #: by (`AchieveStatus(37)`). Not the key: filler rows repeat a name.
    index: Count
    name: DisplayText
    quantity: Numeric
    description: DisplayText
    rewards: DisplayText
    world: str
    #: The Steam achievement this one is registered as (`AchSteam2Reg`). `None`
    #: for an achievement Steam does not carry, and for one the table names more
    #: than once, which is its padding.
    steam_index: Count | None = None
    #: What completing it adds to the arcade's balls per hour
    #: (`AchBallzBonuses`); the `{` of its reward text. `None` where it adds none.
    arcade_ball_bonus: Numeric | None = None
    #: Where the achievements screen shows it within its world's tab, from 0
    #: (`AchieveOrderingz`). `None` where the tab does not list it.
    display_order: Count | None = None

    class Meta:
        match_on = "name"
        kind = "world"
        hide = ("display_order", "index", "steam_index")

    def render(self) -> str:
        return self.name

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """An achievement's reward, its display marks dropped."""
        return BonusFace(name=str(self.name), text=without_marks(text, "*{&"))

    def term_text(self, slot: int | None) -> str:
        """The words a stat formula's term reads of the row: its ``rewards``."""
        return str(self.rewards)
