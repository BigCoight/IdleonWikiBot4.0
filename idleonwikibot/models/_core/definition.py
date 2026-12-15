"""One whole item definition: the common block and whichever other it carries.

`ItemDetailRepo` reads only the ``common`` block, because that is all the item
detail table is. The specific item types need the rest -- an armour piece's
stats, a food's description lines -- so the other two blocks are modelled here
and the three are gathered into one :class:`ItemDefinition`.

The blocks are parsing models. Nothing exports them: each specific item type
copies out the fields that mean something for that type, which is the whole point
of having twenty types rather than one with every field optional.
"""

from __future__ import annotations

import string
from collections.abc import Mapping
from typing import Annotated, Any, Self

from pydantic import BeforeValidator, Field

from idleonwikibot.core.extract.errors import Carried
from idleonwikibot.core.extract.game_values import Json, mapped
from idleonwikibot.models._core.bag_type import BagType
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.class_type import ClassType
from idleonwikibot.models._core.types import Count, Numeric, despace
from idleonwikibot.models.items.item_detail import ItemDetail


class MissingBlock(Carried, ValueError):
    """An item is missing a block the type that reads it needs.

    A weapon with no ``equip`` block has no stats at all, and filling them with
    zeroes would publish a weapon that does nothing. This raises so the row is
    recorded as a problem and left out rather than invented.
    """

    def __init__(self, internal_name: str, block: str) -> None:
        self.internal_name = internal_name
        self.block = block
        super().__init__(
            f"Item {internal_name!r} has no {block!r} block, which its typeGen "
            f"needs. The item definition's shape has changed."
        )


def _item_class(value: Any) -> Any:
    """Normalise the ``Class`` column, which holds two unrelated things.

    On equipment it is a character class, shouted: ``ALL``, ``ARCHER``. On a
    carry bag it is the bag's material category, already properly cased:
    ``Mining``, ``bCraft``. Title-casing the bag values would turn ``bCraft``
    into ``Bcraft`` and no longer match, so the bag types are checked first.
    """
    if not isinstance(value, str):
        return value
    if value in _BAG_TYPES:
        return value
    return string.capwords(value)


#: The bag categories, as the strings they are in the data.
_BAG_TYPES = frozenset(bag.value for bag in BagType)

#: The ``Class`` column: a character class or a carry bag's material category.
ItemClass = Annotated[BagType | ClassType, BeforeValidator(_item_class)]


class EquipBlock(Model):
    """The stats block every wearable, weapon and tool carries.

    ``UQ1`` and ``UQ2`` are the two free-text bonus slots. The game marks an
    unused slot by writing the *string* ``"0"`` in the text column; the value
    column is meaningless on its own, and several items pair a real bonus text
    with a value of zero.
    """

    lv_req_to_equip: Count = Field(alias="lvReqToEquip")
    item_class: ItemClass = Field(alias="Class")
    speed: Count = Field(alias="Speed")
    reach: Count = Field(alias="Reach")
    weapon_power: Count = Field(alias="Weapon_Power")
    strength: Count = Field(alias="STR")
    agility: Count = Field(alias="AGI")
    wisdom: Count = Field(alias="WIS")
    luck: Count = Field(alias="LUK")
    defence: Count = Field(alias="Defence")
    uq1_text: str = Field(alias="UQ1txt")
    uq1_value: Numeric = Field(alias="UQ1val")
    uq2_text: str = Field(alias="UQ2txt")
    uq2_value: Numeric = Field(alias="UQ2val")
    upgrade_slots_left: Count = Field(alias="Upgrade_Slots_Left")

    @property
    def misc_1(self) -> str:
        return _misc(self.uq1_value, self.uq1_text)

    @property
    def misc_2(self) -> str:
        return _misc(self.uq2_value, self.uq2_text)


#: What the game writes in a bonus slot's text column to mean "unused".
NO_BONUS = "0"

#: What the game writes in a description line it has not used.
UNUSED_LINE = "Filler"


#: Words the misc bonus texts keep in capitals.
KEPT_CAPITALS = frozenset({"XP"})


def _misc(value: float, text: str) -> str:
    """Render one of the two free-text bonus slots.

    **The text column alone says whether the slot is used.** Requiring *both*
    columns to be zero publishes ``miscUp2: "00"`` on 744 rows and
    ``miscUp1: "50"`` on one, all of them items with no such bonus at all.

    **A text beginning ``_`` begins with a space.** The game writes the space
    between the value and the words as a leading ``_`` (``_BASE_DAMAGE``),
    and ``capwords`` strips leading whitespace, which glues the two into
    ``250Base Damage``. A text beginning ``%`` has no such space: ``5% Money``.

    **A word in :data:`KEPT_CAPITALS` keeps the game's capitals**:
    ``15%_XP_FROM_MONSTERS`` is ``15% XP From Monsters``.
    """
    if text == NO_BONUS:
        return ""
    return f"{value:g}{bonus_words(text)}"


def bonus_words(text: str) -> str:
    """A bonus slot's text as it follows its value: ``%_ALL_AFK_GAIN`` is ``% All Afk Gain``, ``_BASE_DAMAGE`` `` Base Damage``."""
    words = text.replace("_", " ")
    space = " " if words.startswith(" ") else ""
    shown = " ".join(one.upper() if one.upper() in KEPT_CAPITALS else one for one in string.capwords(words).split(" "))
    return f"{space}{shown}"


class DescriptionBlock(Model):
    """The eight description lines every non-equipment item carries.

    Most lines are ``Filler``. They are joined rather than kept apart because
    that is what they are: one paragraph the game wrapped by hand into
    fixed-width lines.
    """

    desc_line1: str
    desc_line2: str
    desc_line3: str
    desc_line4: str
    desc_line5: str
    desc_line6: str
    desc_line7: str
    desc_line8: str

    @property
    def lines(self) -> list[str]:
        """The description lines that carry text, in order."""
        return [
            line
            for line in (
                self.desc_line1,
                self.desc_line2,
                self.desc_line3,
                self.desc_line4,
                self.desc_line5,
                self.desc_line6,
                self.desc_line7,
                self.desc_line8,
            )
            if line != UNUSED_LINE
        ]

    @property
    def description(self) -> str:
        """The lines joined, with the game's underscores taken out."""
        return " ".join(despace(line) for line in self.lines) + (
            " " if self.lines else ""
        )


class ConsumableBlock(DescriptionBlock):
    """A description block that also says what eating the thing does.

    Only items the engine registered through ``Consumable`` carry these four --
    222 of the 1,225 description blocks in 1.19. The other 1,003 are quest
    items, which have the lines and nothing else, so this is a separate model
    rather than four optional fields: an ore's cooldown is a real number, and a
    quest item's is not zero, it does not exist.
    """

    effect: str = Field(alias="Effect")
    trigger: Numeric = Field(alias="Trigger")
    amount: Numeric = Field(alias="Amount")
    cooldown: Numeric = Field(alias="Cooldown")


#: The keys that tell a consumable block apart from a bare description block.
CONSUMABLE_KEYS = frozenset({"Effect", "Trigger", "Amount", "Cooldown"})


class ItemDefinition(Model):
    """An item's whole entry: the common block plus whichever other it has.

    Measured on 1.19: of 2,441 items, 1,180 carry ``equip``, 1,225 carry
    ``consumable`` and 36 carry neither. No item carries both.
    """

    detail: ItemDetail
    equip: EquipBlock | None = None
    described: DescriptionBlock | ConsumableBlock | None = None

    @classmethod
    def parse(cls, internal_name: str, entry: dict[str, Any]) -> Self:
        """Build from one entry of an item definitions section.

        Raises:
            KeyError: If the entry has no ``common`` block. Every item has one,
                so its absence means the section's shape has changed rather than
                one item being odd.
            ValueError: If a block does not validate.
        """
        detail = detail_of(internal_name, entry)
        equip = entry.get("equip")
        described = entry.get("consumable")
        return cls(
            detail=detail,
            equip=EquipBlock.model_validate(equip) if equip else None,
            described=_describe(described) if described else None,
        )

    def require_equip(self) -> EquipBlock:
        """Raises: MissingBlock: If this item has no ``equip`` block."""
        if self.equip is None:
            raise MissingBlock(self.detail.internal_name, "equip")
        return self.equip

    def require_described(self) -> DescriptionBlock:
        """Raises: MissingBlock: If this item carries no description lines."""
        if self.described is None:
            raise MissingBlock(self.detail.internal_name, "consumable")
        return self.described

    def require_consumable(self) -> ConsumableBlock:
        """Raises: MissingBlock: If this item has no effect, amount or cooldown."""
        if not isinstance(self.described, ConsumableBlock):
            raise MissingBlock(self.detail.internal_name, "consumable effects")
        return self.described


def _describe(block: dict[str, Any]) -> DescriptionBlock:
    """Read a description block as whichever of the two shapes it actually is.

    Decided from the keys present rather than from ``registeredBy``, because the
    keys are what the reader needs and the two have not always agreed: ``bCraft``
    items are registered both ways.
    """
    if set(block) >= CONSUMABLE_KEYS:
        return ConsumableBlock.model_validate(block)
    return DescriptionBlock.model_validate(block)


def detail_of(internal_name: str, entry: Mapping[str, Json]) -> ItemDetail:
    """An item definition's ``common`` block, as its detail.

    Raises:
        KeyError: If the entry has no ``common`` block.
        ValueError: If the block is not a map, or does not validate.
    """
    return ItemDetail.from_entry({
        **mapped(entry["common"], f"item {internal_name} common"),
        "internal_name": internal_name,
        "kind": entry.get("registeredBy", "Item"),
    })
