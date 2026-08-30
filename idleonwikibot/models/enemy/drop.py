"""One row of a drop table."""

from __future__ import annotations

from typing import Any, Self

from idleonwikibot.models.base import Model
from idleonwikibot.models.enums.drop_kind import DropKind
from idleonwikibot.models.types import Numeric

#: What the game writes in the quest column when a drop is not gated on one.
NO_QUEST = "N/A"


class Drop(Model):
    """One thing a table can drop.

    Source row, four columns::

        ["SmithingRecipes1", "0.008", "27", "N/A"]

    The middle two are **chance then quantity**, which is the opposite of the
    order they read in, and is the single easiest thing to get wrong here.

    ``quantity`` is a count for an ordinary item, an index into an anvil tab for
    a recipe, and an encoded talent index for a talent book -- so :attr:`kind`
    is carried rather than left for the consumer to re-derive from the item
    name. All six kinds share these four columns exactly, and identical fields
    do not earn separate classes, so they are one model rather than six.

    ``quest_link`` is what the drop is gated on, and is ``None`` rather than the
    game's ``"N/A"`` for the 2,011 rows of 2,087 that are gated on nothing. It
    usually names a quest; where the engine wraps a spliced drop in a condition
    instead, `overrides/drop_inserts.toml` puts the condition here, which is
    what the game's own column does and what 3.0 published.
    """

    item: str
    chance: Numeric
    quantity: Numeric
    kind: DropKind
    quest_link: str | None = None

    class Meta:
        leaf = True
        match_on = "item"

    @classmethod
    def of(
        cls,
        item: str,
        chance: Any,
        quantity: Any,
        quest_link: str | None = None,
    ) -> Self:
        """Build a drop, classifying it and blanking a missing quest.

        Every route into a ``Drop`` goes through here -- both sections and the
        engine inserts -- so the classification is made in one place rather than
        repeated at each call site, where the three copies would drift.
        Constructing the model directly still works and requires ``kind``, which
        is what reading an exported row back does.
        """
        return cls(
            item=item,
            chance=chance,
            quantity=quantity,
            kind=DropKind.of(item),
            quest_link=None if quest_link == NO_QUEST else quest_link,
        )

    def render(self) -> str:
        quantity = f"{self.quantity:g}x " if self.quantity != 1 else ""
        return f"{quantity}{self.item} ({self.chance:g})"
