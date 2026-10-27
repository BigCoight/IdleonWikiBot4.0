"""LampWish."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import DisplayText, Numeric


class LampWish(Model):
    """One LampWish row."""

    name: DisplayText = column(0)
    #: `LampWishCost = floor(wishes_taken * cost_increment + this)`, for every wish but
    #: the first and third.
    base_cost: Numeric = column(1)
    #: What each wish already taken adds to the cost.
    cost_increment: Numeric = column(2)
    #: Unread: nothing in the game reads column 3, which is `0` or `1`.
    unread_column_3: Numeric = column(3, asked=True)
    desc: DisplayText = column(4)

    #: ``LampBonuses(t, i)``: group ``t``'s ``i``-th value, so much per level of
    #: wish ``min(11, 4 + 2t)`` (``Holes[21][min(11, 4 + 2t)]``).
    BONUSES: ClassVar[str] = "25,10,8;15,40,10;20,35,12;5,1,1;2,2,2"
    #: The Infinite Resources wish (``LampBonuses(99)``) gives ``25 * level``
    #: hundredths; its second mark is a quarter of the first.
    INFINITE_WISH: ClassVar[int] = 7
    INFINITE_PER_LEVEL: ClassVar[float] = 0.25
    #: The marks a wish's text writes its bonuses with, in the order of its values.
    MARKS: ClassVar[tuple[str, ...]] = ("{}~", "#$")

    #: Each mark of the text as a curve of the wish's level, from the values
    #: above; set by the repository, empty for a wish that grants none.
    mark_curves: dict[str, LevelCurve] = {}

    class Meta:
        width = 5
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
