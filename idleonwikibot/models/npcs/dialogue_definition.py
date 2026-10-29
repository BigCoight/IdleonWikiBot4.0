"""The dialogue definitions as the game ships them: each NPC's lines, each a kind and one map of arguments."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.plain_values import PlainValues
from idleonwikibot.models.npcs.exp_type import ExpType


class DialogueArguments(Model):
    """One dialogue line's arguments, under the game's own PascalCase names; a quest line carries the rest.

    A key a line was written without reads as nothing asked: no level, no items, no rewards.
    """

    dialogue_text: str = Field(alias="DialogueText")
    next_index: int = Field(alias="NextIndex")
    level_req: int | None = Field(default=None, alias="LevelReq")
    level_type: ExpType | None = Field(default=None, alias="LevelType")
    quest_name: str = Field(default="", alias="QuestName")
    consume_items: bool = Field(default=False, alias="ConsumeItems")
    inventory_spaces_needed: int = Field(default=0, alias="InventorySpacesNeeded")
    no_space_index: int = Field(default=0, alias="NoSpaceIndex")
    item_type_req: list[str] = Field(default=[], alias="ItemTypeReq")
    item_num_req: list[int] = Field(default=[], alias="ItemNumReq")
    custom_type: str | None = Field(default=None, alias="CustomType")
    custom_array: list[list[str]] = Field(default=[], alias="CustomArray")
    rewards: list[int | str] = Field(default=[], alias="Rewards")


class DialogueDefinition(Model):
    """One line as the game ships it: ``addLine_<kind>`` and its one map of arguments."""

    kind: str
    args: list[DialogueArguments]


class DialogueDefinitions(PlainValues):
    """One NPC's lines, in the order the game indexes them."""

    values: list[DialogueDefinition]
