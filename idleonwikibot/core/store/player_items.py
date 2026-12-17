"""The items a gear sheet can show, by the ``EquipmentOrder`` slot they are worn in.

Read from a capture's data export: ``ItemDetailRepo`` (each item's ``ID`` and
``Type``), ``EquipSlotRepo`` (each item type's slot), and the weapon sheet's two
maps (``WeaponTypeFrameRepo``, ``AttackFramesRepo``). A capture exported before
those maps were read is re-derived, as the monster sheets are.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.player_gear import Worn
from idleonwikibot.core.store.rederive import CannotRederive, rederive
from idleonwikibot.models._core.exported_data import ExportedData, whole_in
from idleonwikibot.repos._core.places import key_of

#: The repositories the weapon sheet's maps are exported under.
MAPS = ("WeaponTypeFrameRepo", "AttackFramesRepo")


@dataclass
class GearItems:
    """The wearable items of one capture, by slot."""

    #: ``(EquipmentOrder row, slot) -> item key -> item``, in the item table's order.
    worn: dict[tuple[int, int], dict[str, Worn]] = field(default_factory=dict)
    type_offsets: dict[str, int] = field(default_factory=dict)
    attack_blocks: dict[str, int] = field(default_factory=dict)

    def at(self, row: int, *slots: int) -> dict[str, Worn]:
        """The items worn in any of ``slots`` of ``row``, the first slot's first."""
        return {key: one for slot in slots for key, one in self.worn.get((row, slot), {}).items()}


def gear_items(version: ArchivedVersion, archive: Archive | None) -> GearItems:
    """Every item the capture lets the player wear, by its slot, and the weapon sheet's maps."""
    data = _data(version, archive)
    slots = {str(row.get("typeGen")): (whole_in(row, "row"), whole_in(row, "slot"))
             for row in data.rows(key_of("EquipSlotRepo")).values()}
    items = GearItems()
    details = key_of("ItemDetailRepo")
    names, kinds = data.texts(details, "displayName"), data.texts(details, "Type")
    for key, row in data.rows(details).items():
        at = slots.get(str(row.get("typeGen")))
        if at is not None:
            items.worn.setdefault(at, {})[key] = Worn(key, names.get(key, key), whole_in(row, "ID"), kinds.get(key, ""))
    items.type_offsets = {str(row.get("weaponType")): whole_in(row, "offset")
                          for row in data.rows(key_of("WeaponTypeFrameRepo")).values()}
    items.attack_blocks = {str(row.get("animation")): whole_in(row, "frames")
                           for row in data.rows(key_of("AttackFramesRepo")).values()}
    return items


def _data(version: ArchivedVersion, archive: Archive | None) -> ExportedData:
    """The capture's data, or its re-derivation where it holds neither weapon map."""
    data = version.data()
    if archive is None or any(data.rows(key_of(one)) for one in MAPS):
        return data
    try:
        return rederive(archive, version.entry, rebuild=True).version.data()
    except CannotRederive:
        return data
