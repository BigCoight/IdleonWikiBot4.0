"""StandItemRepo: the items a stand takes, read from the item table by the stand's rules."""

from __future__ import annotations

from abc import abstractmethod
from dataclasses import dataclass

from idleonwikibot.models._core.definition import (
    NO_BONUS,
    EquipBlock,
    ItemDefinition,
    bonus_words,
)
from idleonwikibot.models._core.plain_values import Document
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.items.stand_item import StandBonus, StandItem
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import keyed_rows_of
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos.items.item_detail_repo import ITEM_SECTION_PREFIX

#: The stats an item gives on a stand, by the game's name for each, as the row names them.
STATS = {"Weapon_Power": "weapon_power", "STR": "strength", "AGI": "agility",
         "WIS": "wisdom", "LUK": "luck", "Defence": "defence"}


@dataclass(frozen=True, slots=True)
class Stand:
    """What a stand's code says it takes: an item of ``kind`` (``typeGen``), of ``item_type`` (``Type``)
    (as the item table names it) where the code asks one, whose craft level is not ``uncraftable``; ``stats`` are what each gives,
    and ``auto_skipped`` the item it does not take on its own from the found list."""

    kind: str
    uncraftable: int
    stats: list[str]
    item_type: str | None = None
    auto_skipped: str | None = None


class StandItemRepo(Repository[StandItem]):
    """Every item a stand takes, keyed by item, in the items' order.

    The stats are refused where the stand's code lists any the row does not hold.
    """

    section_prefix = ITEM_SECTION_PREFIX
    names_from = NameSource.ITEM

    @abstractmethod
    def stand(self) -> Stand | None:
        """The stand's rules, from its fact; None for a build without them."""

    def build(self) -> None:
        stand = self.stand()
        if stand is None:
            return
        if set(stand.stats) != set(STATS):
            self.version.problem(f"{self.__class__.__name__}: the stand gives {stand.stats}, the rows hold {sorted(STATS)}")
            return
        for section in self.resolved_sections():
            for name, held in keyed_rows_of(self.version, Document, section).items():
                definition = ItemDefinition.parse(name, held.values)
                detail, equip = definition.detail, definition.equip
                if (detail.type_gen != stand.kind or detail.level_req_to_craft == stand.uncraftable or equip is None
                        or (stand.item_type is not None and detail.type != stand.item_type)):
                    continue
                self.add(name, _item(name, equip, auto=name != stand.auto_skipped))


def _item(name: str, equip: EquipBlock, *, auto: bool) -> StandItem:
    first, second = equip.uq1_text != NO_BONUS, equip.uq2_text != NO_BONUS
    slots = [StandBonus(bonus=equip.uq1_text, value=equip.uq1_value, words=bonus_words(equip.uq1_text))] if first else []
    if second:
        slots.append(StandBonus(bonus=equip.uq2_text, value=equip.uq2_value, words=bonus_words(equip.uq2_text)))
    return StandItem(
        item=ItemId(name),
        weapon_power=equip.weapon_power, strength=equip.strength, agility=equip.agility,
        wisdom=equip.wisdom, luck=equip.luck, defence=equip.defence,
        bonus1_value=slots[0].value if first else None, bonus1_words=slots[0].words if first else None,
        bonus2_value=slots[-1].value if second else None, bonus2_words=slots[-1].words if second else None,
        bonuses=slots, auto_deposit=auto,
    )
