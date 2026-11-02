"""What each worn item adds to the stats ``TotalStats`` sums."""

from __future__ import annotations

from idleonwikibot.facts.items.worn_slots import WORN_SLOTS
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.items.base_item import BaseItem
from idleonwikibot.models.items.equip_slot import EquipSlot
from idleonwikibot.models.items.worn_item import WornItem
from idleonwikibot.models.items.worn_slots import WornSlots
from idleonwikibot.models.items.worn_stat import WornStat
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.items.equip_slot_repo import EquipSlotRepo
from idleonwikibot.repos.items.specific_item_repo import SpecificItemRepo

#: The item types that only change how a worn trophy or nametag looks: one replica is toggled to show
#: another, and adds nothing (the maintainer). A build where no item has one of them is refused.
COSMETIC_TYPES = ("Replica Trophy", "Replica Nametag")


class WornItemRepo(Repository[WornItem]):
    """Each item whose type goes in a slot ``TotalStats`` sums, keyed by its internal name, with what it adds.

    A power stat counts an item for one power only. In the equipment row that is the first
    ``PowerSuffixes`` word its name holds, or ``Weapon`` (`WornSlots.weapon`) where it holds none; in the
    tools row, the word at its slot's place. Every other stat counts every summed item. A cosmetic
    (`COSMETIC_TYPES`) adds nothing.
    """

    suffixes = Section(Texts, "PowerSuffixes", one=True)
    place = Place("Items")
    specific: SpecificItemRepo
    slots: EquipSlotRepo

    def build(self) -> None:
        worn = self.fact(WORN_SLOTS)
        if worn is None:
            return
        powers = {one.power for one in WornStat if one.power is not None}
        for word in sorted(powers ^ {worn.weapon, *self.suffixes.values}):
            self.version.problem(f"WornStat: the power {word!r} is not both a WornStat and a PowerSuffixes word")
        held = {str(item.type) for item in self.specific.as_list}
        for kind in COSMETIC_TYPES:
            if kind not in held:
                self.version.problem(f"WornItemRepo: no item is of the cosmetic type {kind!r}")
        for name, item in self.specific.items():
            slot = self.slots.get(item.type_gen.value)
            if slot is None or not slot.summed or str(item.type) in COSMETIC_TYPES:
                continue
            if amounts := self._amounts(name, item, slot, worn):
                self.add(name, WornItem(amounts=amounts, gate=slot.gate, in_dungeon=worn.dungeon in name))

    def _amounts(self, name: str, item: BaseItem, slot: EquipSlot, worn: WornSlots) -> dict[WornStat, Count]:
        """What ``item`` adds from ``slot``, each worn stat it adds to, in `WornStat`'s order."""
        found: dict[WornStat, Count] = {}
        for stat in WornStat:
            if amount := self._adds(name, item, stat, slot, worn):
                found[stat] = amount
        return found

    def _adds(self, name: str, item: BaseItem, stat: WornStat, slot: EquipSlot, worn: WornSlots) -> Count:
        """What ``item`` adds to ``stat`` from ``slot``: its column, where the stat counts it."""
        if stat.power is None:
            return item.column(stat)
        if slot.row != worn.power_row:
            gives = slot.power_suffix
        else:
            gives = next((word for word in self.suffixes.values if word in name), worn.weapon)
        return item.column(stat) if gives == stat.power else 0
