"""The equipment slot an item type goes in, and whether ``TotalStats`` sums it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.type_gen import TypeGen


class EquipSlot(Model):
    """Where an item of ``type_gen`` is worn: its ``EquipmentOrder`` row (0 equipment, 1 tools, 2 food) and
    the first slot there that takes the type, as dragging an item places it (``EquipmentTypeReq[row]
    .indexOf(typeGen)``); two rings take the second ring slot only once the first is full.

    ``summed`` is whether ``TotalStats`` adds what the slot holds to a stat (`WornSlots`); ``gate`` the
    ``Gallery`` switch that turns the slot off, None for a slot always summed; ``weapon_power`` whether
    ``Weapon_Power`` reads the slot's row. ``power_suffix`` is, in the tools row, the ``PowerSuffixes`` word
    at the slot's place, the skill whose power the slot gives (``Mining_Power``).
    """

    type_gen: TypeGen
    row: int
    slot: int
    summed: bool
    gate: str | None = None
    weapon_power: bool = False
    power_suffix: str | None = None

    class Meta:
        hide = ("row", "slot")
        match_on = "type_gen"
