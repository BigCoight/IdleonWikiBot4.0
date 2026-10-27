"""The common block carried by every item definition."""

from __future__ import annotations

from typing import Any

from pydantic import Field, model_validator

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.type_gen import TypeGen
from idleonwikibot.models._core.types import Count, DisplayText, TitleText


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

    **That structure has to be read, not flattened.** Taking every
    ``b.h.X = Y`` assignment in the function into one dictionary regardless of
    which sub-map it belongs to lands ``common`` and ``consumable`` fields side
    by side.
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
    #: field for both: a number for craftables, and one of ten category labels
    #: otherwise -- DUNGEON, NPC, TalentPoints, KeysAll, ObolFragments,
    #: AFKdoubles, ColosseumTickets, DeliveryBoxMisc, SilverPens, Gems. The
    #: labels are not validated against that list: a new one is a new source of
    #: items, not a bad row, and the coercion below tells them apart by whether
    #: the value is a number. A category label such as
    #: ``"DUNGEON"`` or ``"TalentPoints"`` otherwise. Forcing the whole field
    #: through an integer type that returns -1 on failure records a crafting
    #: level of -1 on all 82 items with a label, silently.
    craft_category: str | None = None

    class Meta:
        match_on = "internal_name"
        #: `typeGen` is the token that picks which of the twenty item models gets
        #: built and `ID` is the row's own number in the game's table. Both are how
        #: the data is addressed rather than anything about the item; `Type` says the
        #: same thing to a reader in their own words.
        hide = ("type_gen", "item_id", "internal_name")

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
