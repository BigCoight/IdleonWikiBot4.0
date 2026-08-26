"""The common block carried by every item definition."""

from __future__ import annotations

from typing import Any

from pydantic import Field, model_validator

from idleonwikibot.models.base import Model
from idleonwikibot.models.enums.type_gen import TypeGen
from idleonwikibot.models.types import Count, DisplayText, TitleText

#: What the game puts in ``lvReqToCraft`` when the item is not craftable. These are
#: category labels, not levels: see :class:`ItemDetail`.
CRAFT_CATEGORIES = frozenset(
    {
        "DUNGEON",
        "NPC",
        "TalentPoints",
        "KeysAll",
        "ObolFragments",
        "AFKdoubles",
        "ColosseumTickets",
        "DeliveryBoxMisc",
        "SilverPens",
        "Gems",
    }
)


class ItemDetail(Model):
    """The common block every item definition carries.

    Unlike the positional sections, the item definitions are *keyed*: the bundle
    builds each item as a map of named attributes, which the extractor hands back
    as a dictionary::

        "Copper": {
            "common": {"displayName": "Copper_Ore", "sellPrice": 3,
                       "typeGen": "bOre", "ID": 0, "Type": "ORE",
                       "lvReqToCraft": "0"},
            "consumable": {...},
            "registeredBy": "Consumable"
        }

    3.0 could not see that structure. Its regex flattened every ``b.h.X = Y``
    assignment in the function into one dictionary regardless of which sub-map it
    belonged to, so ``common`` and ``consumable`` fields landed side by side.
    """

    internal_name: str
    display_name: DisplayText = Field(alias="displayName")
    sell_price: Count = Field(alias="sellPrice")
    type_gen: TypeGen = Field(alias="typeGen")
    item_id: Count = Field(alias="ID")
    # The game capitalises this one, and it collides with the Python builtin.
    type: TitleText = Field(alias="Type")

    #: Which engine method registered this item: Equip, Consumable, Quest or Item.
    #: Quests and consumables are structurally identical, so this is the only thing
    #: telling them apart.
    kind: str

    #: The crafting level requirement, for items that can be crafted.
    level_req_to_craft: Count | None = None

    #: Where a non-craftable item comes from instead. The game overloads a single
    #: field for both: a number for craftables, a category label such as
    #: ``"DUNGEON"`` or ``"TalentPoints"`` otherwise. 3.0 forced the whole field
    #: through an integer type that returned -1 on failure, so all 82 items with a
    #: label silently recorded a crafting level of -1.
    craft_category: str | None = None

    class Meta:
        match_on = "internal_name"

    @model_validator(mode="before")
    @classmethod
    def _split_craft_requirement(cls, data: Any) -> Any:
        if not isinstance(data, dict) or "lvReqToCraft" not in data:
            return data
        values = dict(data)
        raw = values.pop("lvReqToCraft")
        try:
            values["level_req_to_craft"] = int(float(raw))
        except (TypeError, ValueError):
            values["craft_category"] = str(raw)
        return values

    def render(self) -> str:
        return self.display_name

    @property
    def is_craftable(self) -> bool:
        return self.level_req_to_craft is not None

    @property
    def is_filler(self) -> bool:
        """Placeholder entries the game ships but never shows."""
        return self.display_name.lower() in {"filler", "blank", "error", "null"}
