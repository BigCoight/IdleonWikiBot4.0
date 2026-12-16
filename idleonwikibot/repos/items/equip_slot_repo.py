"""The equipment slot each item type goes in."""

from __future__ import annotations

from idleonwikibot.facts.items.worn_slots import WORN_SLOTS
from idleonwikibot.models._core.plain_values import TextRows, Texts
from idleonwikibot.models._core.type_gen import TypeGen
from idleonwikibot.models.items.equip_slot import EquipSlot
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class EquipSlotRepo(Repository[EquipSlot]):
    """`EquipmentTypeReq`, one row per item type, keyed by the ``typeGen``, with what ``TotalStats`` reads
    of the slot (`WORN_SLOTS`).

    The section lists, per ``EquipmentOrder`` row, the type each slot takes; a type held twice is placed in
    its first slot. A slot holding a number where a type belongs (the tools row ends ``"8"``) takes no item
    type and gives no row. ``PowerSuffixes`` names the tools row's slots by skill, in order.
    """

    rows = Section(TextRows, "EquipmentTypeReq", one=True)
    suffixes = Section(Texts, "PowerSuffixes", one=True)
    place = Place("Items", plumbing=True)

    def build(self) -> None:
        worn = self.fact(WORN_SLOTS)
        if worn is None:
            return
        for row, accepted in enumerate(self.rows.values):
            for slot, shipped in enumerate(accepted):
                if shipped.isdigit() or self.contains(shipped):
                    continue
                summed = slot < worn.slots_in(row)
                tools = row == 1 and slot < len(self.suffixes.values)
                self.add(shipped, EquipSlot(
                    type_gen=TypeGen(shipped), row=row, slot=slot, summed=summed,
                    gate=worn.gate_of(row, slot) if summed else None,
                    weapon_power=summed and row == worn.power_row,
                    power_suffix=self.suffixes.values[slot] if tools else None))
