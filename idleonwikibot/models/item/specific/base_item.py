"""What every item is, whatever else it turns out to be."""

from __future__ import annotations

from typing import Self

from pydantic import Field

from idleonwikibot.models.base import Model
from idleonwikibot.models.enums.type_gen import TypeGen
from idleonwikibot.models.item.definition import ItemDefinition
from idleonwikibot.models.types import Count, DisplayText, TitleText


class BaseItem(Model):
    """The five things true of every item, and the root of the item union.

    Items that are only ever a name and a price -- bars, logs, leaves -- are
    exported as this and nothing more. Everything else is a subclass adding what
    its kind of item actually has, which is why there are twenty of them rather
    than one model with sixty optional fields.

    ``typeGen`` is the discriminator: it is what the repository dispatched on to
    choose the subclass, so it is also what tells the TypeScript union which
    member a row is.
    """

    internal_name: str
    display_name: DisplayText
    sell_price: Count
    type_gen: TypeGen

    # Spelled as the game spells it, matching `ItemDetail`. That model carries
    # the capital because it parses the game's own key; this one carries it so
    # the two item exports do not disagree about what the field is called.
    type: TitleText = Field(alias="Type")

    class Meta:
        match_on = "internal_name"
        kind = "type"
        #: The token that decides which of the twenty item models gets built.
        #: Written for us: it is how this repository dispatches, and a reader
        #: told `aHelmetMTX` learns nothing that `Type` has not already said in
        #: their own words.
        hide = ("type_gen",)

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        """Build from the common block, which every item has."""
        detail = definition.detail
        # `model_validate` rather than the constructor, as everywhere else that
        # builds from game data: the constructor's signature is written in terms
        # of aliases, so `type=` would not type-check against `Type`.
        return cls.model_validate(
            {
                "internal_name": detail.internal_name,
                "display_name": detail.display_name,
                "sell_price": detail.sell_price,
                "type_gen": detail.type_gen,
                "type": detail.type,
            }
        )

    def render(self) -> str:
        return self.display_name
