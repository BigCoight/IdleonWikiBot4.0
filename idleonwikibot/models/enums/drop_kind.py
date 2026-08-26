"""What kind of thing a drop-table row drops."""

from __future__ import annotations

from enum import StrEnum

#: An anvil recipe drop. The item name is `SmithingRecipes<tab>` and the row's
#: quantity is an index into that tab, not a count.
RECIPE_PREFIX = "SmithingRecipes"

#: A talent book drop. The quantity encodes the talent's index: its first digit
#: says how many digits follow that are the index itself.
TALENT_PREFIX = "TalentBook"

#: A card drop. 3.0 tested the first *four* characters, which also matched
#: `CardPack6` -- a pack of cards rather than a card -- and gave it a row
#: nothing ever looked up.
CARD_PREFIX = "Cards"

#: Money. The only drop whose item name is not an item.
COIN_NAME = "COIN"

#: A row that drops from another table rather than an item. Matched anywhere in
#: the name, not as a prefix, so `SuperDropTable2` is caught too.
SUB_TABLE_MARKER = "DropTable"


class DropKind(StrEnum):
    """How a drop row's `item` and `quantity` columns should be read.

    Every row of every drop table is the same four columns -- measured, 2,087 of
    2,087 in 1.19 -- so this is not a shape, it is a reading. 3.0 expressed the
    same six cases as six classes carrying identical fields, which bought
    nothing here and would have emitted six identical TypeScript interfaces.
    Decision 111.

    The distinction is not cosmetic: a `Recipe` row's quantity is an index into
    an anvil tab, a `Talent` row's quantity encodes a talent index, and a
    `SubTable` row's item is a table rather than a thing. Reading any of them as
    a count gives a plausible wrong number.
    """

    Item = "Item"
    Recipe = "Recipe"
    Talent = "Talent"
    Coin = "Coin"
    Card = "Card"
    SubTable = "SubTable"

    @classmethod
    def of(cls, item: str) -> DropKind:
        """Classify a drop by the item name the game wrote in column 0."""
        if item.startswith(RECIPE_PREFIX):
            return cls.Recipe
        if item.startswith(TALENT_PREFIX):
            return cls.Talent
        if item == COIN_NAME:
            return cls.Coin
        if item.startswith(CARD_PREFIX):
            return cls.Card
        if SUB_TABLE_MARKER in item:
            return cls.SubTable
        return cls.Item
