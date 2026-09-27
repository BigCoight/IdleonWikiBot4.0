"""One playable class."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric


class GameClass(Model):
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
    #: The seven columns below are `ClassFamilyBonuses`; the two after them come
    #: from other tables and have no column here.
    family_bonus: DisplayText = at(0)
    #: Numeric on the classes that have a family bonus and the game's blank `_`
    #: on the ones that do not, so `None` says which.
    x1: MaybeNumeric = at(1)
    x2: MaybeNumeric = at(2)
    #: `add`, `txt` and friends -- the game's word for how the bonus scales.
    family_scaling: DisplayText = at(3)
    x3: DisplayText = at(4)
    x4: DisplayText = at(5)
    x5: DisplayText = at(6)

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

    def render(self) -> str:
        return str(self.name)
