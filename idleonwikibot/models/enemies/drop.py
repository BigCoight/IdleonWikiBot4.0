"""One row of a drop table."""

from __future__ import annotations

from typing import Any, Self

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.enemies.numbers import positional

#: What the game writes in the quest column when a drop is not gated on one.
NO_QUEST = "N/A"


def talent_index(quantity: int) -> int:
    """Which talent a talent book drop grants.

    The game packs the number into the quantity: the first digit says how many
    digits after it are the index itself.
    """
    packed = str(quantity)
    width = int(packed[0]) if packed[:1].isdigit() else 0
    return int(packed[1 : width + 1] or 0)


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
    instead, `overrides/tables/drop_inserts.toml` puts the condition here, which is
    what the game's own column does.
    """

    item: str
    chance: Numeric
    quantity: Numeric
    kind: DropKind
    quest_link: str | None = None

    class Meta:
        whole = True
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
        """One drop as a sentence: how many of what, and how often.

        Both numbers positionally, never as an exponent -- ``3e-07`` is the
        chance of a card that falls once in three million, and a reader shown
        that is being shown the notation Python prints rather than the number.
        """
        quantity = f"{positional(self.quantity)}x " if self.quantity != 1 else ""
        return f"{quantity}{self.item} ({positional(self.chance)})"
