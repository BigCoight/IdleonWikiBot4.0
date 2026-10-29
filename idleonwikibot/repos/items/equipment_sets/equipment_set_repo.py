"""The equipment sets."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models._core.plain_values import TextRows, number_of, whole_of
from idleonwikibot.models.items.equipment_sets.equipment_set import EquipmentSet
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.overrides.constants.items.equipment_sets import META_WIDTH
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: A set's four lists, in the order the section holds them.
ARMOUR = section_column(0)
TOOLS = section_column(1)
WEAPONS = section_column(2)
META = section_column(3)

#: The metadata row: how many tools and weapons are needed, the bonus, and the
#: bonus text wrapped two ways.

#: The game's word for an empty list.
NONE = "none"


class EquipmentSetRepo(Repository[EquipmentSet]):
    r"""`EquipmentSets`, keyed by the set's internal name.

    The section is a mapping already, so nothing here reads its text. A regular
    expression over it -- `e\.h\.(\w+) = \[(.*?)\]\),` with `DOTALL` -- has to be
    widened the first time a nested array appears.

    ``display_order`` comes from a `RANDOlist` entry naming the sets in the
    order the interface shows them; it holds all 19 and is named here for the
    first time.
    """

    set_lists = KeyedSection(TextRows, "EquipmentSets")
    place = Place("Equipment Sets")

    rando: RandoListRepo

    def build(self) -> None:
        order = self._order()
        for name, held in self.set_lists.items():
            lists = held.values
            if len(lists) != META + 1:
                self.version.problem(
                    f"EquipmentSets[{name}] holds {len(lists)} list(s); a set is "
                    f"{META + 1}"
                )
                continue
            meta = lists[META]
            if len(meta) != META_WIDTH:
                self.version.problem(
                    f"EquipmentSets[{name}] has {len(meta)} metadata value(s); "
                    f"expected {META_WIDTH}"
                )
                continue
            self.add(
                str(name),
                EquipmentSet(
                    name=str(name),
                    display_order=order.get(str(name), -1),
                    armour=_items(lists[ARMOUR]),
                    tools=_items(lists[TOOLS]),
                    weapons=_items(lists[WEAPONS]),
                    tools_required=whole_of(meta[0]),
                    weapons_required=whole_of(meta[1]),
                    bonus_value=number_of(meta[2]),
                    description=meta[3],
                    description_wide=meta[4],
                ),
            )

    def _order(self) -> dict[str, int]:
        """Set name to where the interface lists it."""
        try:
            listing = self.rando.elements("equipment_sets_display_order")
        except KeyError:
            self.version.problem(
                "RANDOlist has no entry named 'equipment_sets_display_order', "
                "so the sets have no interface order"
            )
            return {}
        return {str(name): position for position, name in enumerate(listing)}


def _items(entries: Any) -> list[str]:
    """A set's item list, with the game's `none` read as empty."""
    return [str(entry) for entry in entries if str(entry) != NONE]
