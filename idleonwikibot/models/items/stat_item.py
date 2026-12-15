"""An item with equipment statistics."""

from __future__ import annotations

from typing import Any, Protocol, Self, runtime_checkable

from idleonwikibot.models._core.bag_type import BagType
from idleonwikibot.models._core.class_type import ClassType
from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.items.base_item import BaseItem
from idleonwikibot.models.items.worn_stat import WornStat


@runtime_checkable
class SplitsPower(Protocol):
    """An item whose ``Weapon_Power`` column is split, the skill's share kept apart (`skill_split`)."""

    skill_power: Count


class StatItem(BaseItem):
    """Everything a wearable, weapon or tool has in common.

    Never exported on its own -- every item that reaches here is an armour
    piece, a weapon, a tool, an obol, a skull or a keychain, each of which adds
    something. It exists so those six do not repeat fifteen fields.

    The stat names are 4.0's rather than the game's shouted ``STR``/``AGI``:
    the game's spelling is kept where the field is *parsed* (`EquipBlock`) and
    dropped where it is *published*.
    """

    level_req_to_craft: Count | None = None
    level_req_to_equip: Count
    item_class: BagType | ClassType
    weapon_power: Count
    strength: Count
    agility: Count
    wisdom: Count
    luck: Count
    defence: Count

    #: The two free-text bonus slots, rendered. Empty where the item has none.
    misc_1: str
    misc_2: str
    #: The first slot's number (``UQ1val``), which a drop's roll and an upgrade stone's misc bonus add to.
    misc_1_value: Numeric = 0

    upgrade_slots_left: Count

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        return cls(**cls.stats(definition))

    def second_bonus(self) -> tuple[str, bool]:
        return self.misc_2, False

    def first_bonus_value(self) -> Numeric | None:
        """``UQ1val`` where the item has a first bonus; an item whose ``UQ1txt`` is ``0`` has none."""
        return self.misc_1_value if self.misc_1 else None

    def column(self, stat: WornStat) -> Count:
        """The item's value in the ``ItemDefinitions`` column ``TotalStats`` sums for ``stat``: a power stat's
        is ``Weapon_Power`` whole, skill power counted back in. No item has an ``Accuracy`` column:
        `EquipBlock` refuses a key it does not declare."""
        if stat.power is not None:
            return self.weapon_power + (self.skill_power if isinstance(self, SplitsPower) else 0)
        columns = {WornStat.STR: self.strength, WornStat.AGI: self.agility, WornStat.WIS: self.wisdom,
                   WornStat.LUK: self.luck, WornStat.DEFENCE: self.defence}
        return columns.get(stat, 0)

    @classmethod
    def stats(cls, definition: ItemDefinition) -> dict[str, Any]:
        """The common statistics, as keyword arguments for a subclass.

        Subclasses override single entries afterwards rather than restating all
        twenty: an armour piece moves its power from ``weapon_power`` to
        ``skill_power``, and a skull reads its charge out of the craft level.

        Raises:
            MissingBlock: If the item has no ``equip`` block.
        """
        equip = definition.require_equip()
        return {
            **BaseItem.from_definition(definition).model_dump(),
            "level_req_to_craft": definition.detail.level_req_to_craft,
            "level_req_to_equip": equip.lv_req_to_equip,
            "item_class": equip.item_class,
            "weapon_power": equip.weapon_power,
            "strength": equip.strength,
            "agility": equip.agility,
            "wisdom": equip.wisdom,
            "luck": equip.luck,
            "defence": equip.defence,
            "misc_1": equip.misc_1,
            "misc_1_value": equip.uq1_value,
            "misc_2": equip.misc_2,
            "upgrade_slots_left": equip.upgrade_slots_left,
        }


def skill_split(power: Count, skill: str) -> tuple[Count, Count]:
    """Split a power value between weapon power and skill power.

    The game has one ``Weapon_Power`` column and uses it for both. Which it
    means is decided by whether the item names a skill, so the two are separated
    here rather than published as one ambiguous number.
    """
    return (0, power) if skill else (power, 0)

