"""What every item is, whatever else it turns out to be."""

from __future__ import annotations

from typing import Self

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.type_gen import TypeGen
from idleonwikibot.models._core.types import Count, DisplayText, Numeric, TitleText
from idleonwikibot.models.items.worn_stat import WornStat


class BaseItem(Model):
    """What is true of every item, and the root of the item union.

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

    #: Which engine method registered this item: Equip, Consumable, Quest or
    #: Item. Quests and consumables are structurally identical, so this is the
    #: only thing telling them apart, and it is true of all 2,461 -- 1,188
    #: Equip, 1,015 Quest, 222 Consumable, 36 Item.
    kind: str = ""

    #: Where a non-craftable item comes from instead: `DUNGEON`, `NPC`,
    #: `TalentPoints`, `Gems`, `KeysAll`, `ObolFragments`, `AFKdoubles`,
    #: `ColosseumTickets`, `DeliveryBoxMisc`, `SilverPens` -- 82 items.
    #:
    #: **The craft-level column is not here and this is why.** The game
    #: overloads one field for both, and outside equipment its number is not a
    #: level at all: 2 on all 280 cards, 3 on all 54 stones, 5 on all 32
    #: statues, 1 on all 102 carry bags. Where it *is* a craft level, the item
    #: is a `StatItem` and carries it already; where it is not, the models that
    #: read it publish what it actually means -- a chest's slots, a skull's
    #: charge, a bag's level. Only this half of the overload had nowhere to go.
    craft_category: str | None = None

    class Meta:
        match_on = "internal_name"
        kind = "type"
        #: `type_gen` is the token that decides which of the twenty item models
        #: gets built. Written for this code: it is how the repository
        #: dispatches, and
        #: a reader told `aHelmetMTX` learns nothing that `Type` has not already
        #: said in their own words.
        #:
        #: `display_name` and `internal_name` are the item's identity, and they
        #: are the **only** two of this model's seven fields that `Item` also
        #: has. `Item` lifts the specific block onto the row, so both were
        #: written twice under a heading that was already the name: a ring
        #: renamed said `Display name | Bronze Div Ring | Silver Div Ring`, and
        #: then said it again. Hidden here rather than on `Item`, because the
        #: model that owns the field is the one that declares -- and the
        #: repository whose rows this *is* has no changelog page of its own.
        hide: tuple[str, ...] = ("type_gen", "display_name", "internal_name")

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
                "kind": detail.kind,
                "craft_category": detail.craft_category,
            }
        )

    def column(self, stat: WornStat) -> Count:
        """The item's value in the column ``TotalStats`` sums for ``stat``, which only an item with
        equipment stats has (`StatItem`).

        Raises:
            TypeError: For an item with no equipment stats, which no slot ``TotalStats`` sums can hold.
        """
        raise TypeError(f"{self.internal_name} ({self.type_gen}) has no {stat} column: it has no equipment stats")

    def second_bonus(self) -> tuple[str, bool]:
        """The item's second bonus, and whether the game rolls it: none on an item with no equipment stats."""
        return "", False

    def first_bonus_value(self) -> Numeric | None:
        """The number in the item's first bonus: none on an item with no equipment stats."""
        return None

    def render(self) -> str:
        return self.display_name
