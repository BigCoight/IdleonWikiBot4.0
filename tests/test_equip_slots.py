from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.equip_slot_repo import EquipSlotRepo
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo


def test_the_worn_rows_take_item_types_and_only_they_are_summed(newest: Callable[[], Version]) -> None:
    source = Source.for_version(newest())
    slots = source.repo(EquipSlotRepo).as_list
    held = {item.type_gen for item in source.repo(ItemDetailRepo).as_list}
    assert {slot.type_gen for slot in slots} <= held
    assert {slot.row for slot in slots if slot.summed} == {0, 1}
    assert all(slot.summed for slot in slots if slot.gate is not None or slot.weapon_power)
    assert {slot.row for slot in slots if slot.weapon_power} == {0}
