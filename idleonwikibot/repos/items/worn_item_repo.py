"""What each worn item, obol and stand's item adds to the stats ``TotalStats`` sums."""

from __future__ import annotations

from idleonwikibot.facts.items.worn_slots import WORN_SLOTS
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.items.base_item import BaseItem
from idleonwikibot.models.items.item_kinds import of_kind
from idleonwikibot.models.items.obol_item import ObolItem
from idleonwikibot.models.items.worn_item import WornItem
from idleonwikibot.models.items.worn_slots import WornSlots
from idleonwikibot.models.items.worn_stat import WornStat, WornTotal
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.items.equip_slot_repo import EquipSlotRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.items.specific_item_repo import SpecificItemRepo
from idleonwikibot.repos.items.stand_item_repo import StandItemRepo
from idleonwikibot.repos.world_3.hat_rack.hat_rack_hat_repo import HatRackHatRepo
from idleonwikibot.repos.world_4.cape_vine.cape_vine_cape_repo import CapeVineCapeRepo

#: The item types that only change how a worn trophy or nametag looks: one replica is toggled to show
#: another, and adds nothing (the maintainer). A build where no item has one of them is refused.
COSMETIC_TYPES = ("Replica Trophy", "Replica Nametag")


class WornItemRepo(Repository[WornItem]):
    """Each row whose stats ``TotalStats`` sums, keyed ``{repository}|{key}`` (`WornItem.row`), with what
    it adds: the items whose type goes in a summed slot, the obols, and the Hat Rack's and Cape Vine's items.

    A power stat counts an item for one power only. In the equipment row, and for an obol, that is the
    first ``PowerSuffixes`` word its name holds, or ``Weapon`` (`WornSlots.weapon`) where it holds none;
    in the tools row, the word at its slot's place. A stand adds each stat its code lists under the stat's
    own name, so to no power but ``Weapon_Power``. Every other stat counts every row. A cosmetic
    (`COSMETIC_TYPES`) adds nothing.
    """

    suffixes = Section(Texts, "PowerSuffixes", one=True)
    place = Place("Items")
    specific: SpecificItemRepo
    slots: EquipSlotRepo
    hats: HatRackHatRepo
    capes: CapeVineCapeRepo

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
        obols = {obol.internal_name for obol in of_kind(self.specific.as_list, ObolItem)}
        for name, item in self.specific.items():
            if name in obols:
                self._add(name, item, self._amounts(item, self._named_power(name, worn)), WornTotal.OBOLS)
                continue
            slot = self.slots.get(item.type_gen.value)
            if slot is None or not slot.summed or str(item.type) in COSMETIC_TYPES:
                continue
            power = slot.power_suffix if slot.row != worn.power_row else self._named_power(name, worn)
            self._add(name, item, self._amounts(item, power), WornTotal.WORN,
                      gate=slot.gate, in_dungeon=worn.dungeon in name)
        self._stand(self.hats, HatRackHatRepo.__name__, WornTotal.HAT_RACK)
        self._stand(self.capes, CapeVineCapeRepo.__name__, WornTotal.CAPE_VINE)

    def _add(self, name: str, item: BaseItem, amounts: dict[WornStat, Count], total: WornTotal, *,
             gate: str | None = None, in_dungeon: bool = False) -> None:
        """An item row of ``ItemRepo`` that adds ``amounts``, where it adds any."""
        if amounts:
            row = WornItem(repository=ItemRepo.__name__, key=name, name=str(item.display_name or name), total=total,
                           amounts=amounts, gate=gate, in_dungeon=in_dungeon)
            self.add(row.row, row)

    def _stand(self, stand: StandItemRepo, repository: str, total: WornTotal) -> None:
        """Each of ``stand``'s items (rows of ``repository``) that adds a stat, by the stat's own name."""
        for key, item in stand.items():
            if amounts := item.amounts():
                row = WornItem(repository=repository, key=key, name=item.display_name or key, total=total,
                               amounts=amounts)
                self.add(row.row, row)

    def _named_power(self, name: str, worn: WornSlots) -> str:
        """The power an item counts for by its name: the first ``PowerSuffixes`` word it holds, else the weapon's."""
        return next((word for word in self.suffixes.values if word in name), worn.weapon)

    @staticmethod
    def _amounts(item: BaseItem, power: str | None) -> dict[WornStat, Count]:
        """What ``item`` adds, counted for ``power``, each worn stat it adds to, in `WornStat`'s order."""
        found: dict[WornStat, Count] = {}
        for stat in WornStat:
            if (stat.power is None or stat.power == power) and (amount := item.column(stat)):
                found[stat] = amount
        return found

