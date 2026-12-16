"""One playable class."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.columns import column, held
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.term_row import KeyedByIndex
from idleonwikibot.models._core.types import Count, DisplayText


class GameClass(BonusCurved, KeyedByIndex):
    """A class: what it gives the family and the account, and what it becomes.

    Four tables describe the classes between them. They are joined by class
    id: the *n*th entry of each, `ClassNames` included, is the same class, the
    way the game reads them. `ClassNames[0]` is `0` and is no class.

    ``promotions`` holds indices into this same list. They are kept as indices
    rather than resolved to names, because a class promoting into another is a
    link and the reader has the list.
    """

    index: Count
    name: DisplayText

    #: What every character gains when one of this class exists in the family.
    #: The seven columns of `ClassFamilyBonuses` are this and the two curves
    #: below; the fields after them come from other tables.
    family_bonus: DisplayText = column(0)
    #: How the bonus grows with the family's level: the game fills the `{` of
    #: `family_bonus` with `FormatBonuses(level, func, x1, x2)` over columns 3,
    #: 1 and 2. A class with no family bonus has the game's blank `_` for both
    #: arguments.
    family_scaling: Scaling | None = held(func=3, x1=1, x2=2)
    #: The second curve, which fills the `}` of `family_bonus` the same way
    #: from columns 6, 4 and 5. It is `txt` with blank arguments on every class
    #: today.
    second_family_scaling: Scaling | None = held(func=6, x1=4, x2=5)

    #: The account-wide bonus and the level at which it arrives.
    account_bonus: DisplayText = ""
    account_bonus_level: Count = 0

    #: Classes this one can be promoted into, by index.
    promotions: list[Count] = []

    #: Where the Family screen lists this class's bonus, from
    #: `ClassFamilyBonusDISPorder`; `None` for a class it leaves out.
    family_bonus_order: Count | None = None

    class Meta:
        match_on = "name"
        hide = ("family_bonus_order", "index")

    def render(self) -> str:
        return str(self.name)

    #: What the family bonus's ``}`` is at each level.
    second_curve: LevelCurve | None = None

    #: ``FormatBonuses(level, func, x1, x2)`` over the family scaling.
    scaled_by: ClassVar[str] = "family_scaling"

    def other_curves(self) -> dict[str, LevelCurve | None]:
        """The curves of the row's other marks, by field."""
        return {
            "second_curve": LevelCurve.of(self.second_family_scaling),
        }

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A family bonus's curve, and the second its `}` reads."""
        return BonusFace(name=str(self.name), text=text, curve=counted(self.bonus_curve),
                         second_curve=counted(self.second_curve))

    def term_text(self, slot: int | None) -> str:
        """The words a stat formula's term reads of the row: its ``family_bonus``."""
        return str(self.family_bonus)
