"""A numbered bonus line, as the game's three id-to-bonus tables hold it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import KeyedById, WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText


class BonusMap(Model, KeyedById, WordsInBonus):
    """One entry of an id-to-bonus table.

    Three sections share this shape exactly -- `IDforCardBonus`,
    `IDforCardSETbonus` and `IDforETCbonus` -- so they share one model rather
    than three identical ones: identical fields do not earn separate classes,
    and three copies would emit three identical
    TypeScript interfaces. Which table an entry came from is the repository, not
    the row.

    The id is the game's own and is not positional: `IDforCardBonus` starts at 1
    and `IDforCardSETbonus` at 0, so the key is the number the table states
    rather than the entry's place in it.

    ``bonus`` keeps the game's `{` placeholder, which marks where a computed
    value is substituted. Filling it in is the consumer's job -- the number
    depends on the card's star level, which this table does not carry.
    """

    id: Count
    bonus: DisplayText

    class Meta:
        match_on = "id"
        hide = ("id",)

    def render(self) -> str:
        return f"{self.id}: {self.bonus}"
