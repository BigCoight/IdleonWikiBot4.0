"""CapeVineCape."""

from __future__ import annotations

from idleonwikibot.facts.world_4.cape_vine.cape_vine_rules import CAPE_VINE_RULES
from idleonwikibot.models._core.definition import (
    NO_BONUS,
    EquipBlock,
    ItemDefinition,
    bonus_words,
)
from idleonwikibot.models._core.plain_values import Document
from idleonwikibot.models.world_4.cape_vine.cape_vine_cape import (
    CapeVineBonus,
    CapeVineCape,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import keyed_rows_of
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_detail_repo import ITEM_SECTION_PREFIX

#: The stats a cape gives on the vine, by the game's name for each, as the row names them.
STATS = {"Weapon_Power": "weapon_power", "STR": "strength", "AGI": "agility",
         "WIS": "wisdom", "LUK": "luck", "Defence": "defence"}


class CapeVineCapeRepo(Repository[CapeVineCape]):
    """Every cape the Cape Vine takes, keyed by item, in the items' order.

    The vine takes an item of the kind its code names whose craft level is not the
    mark of an item it never takes; each gives the stats the code lists and its two
    bonus slots. The stats are refused where the code lists any the row does not hold.
    """

    section_prefix = ITEM_SECTION_PREFIX
    names_from = NameSource.ITEM
    place = Place("Cape Vine")

    def build(self) -> None:
        rules = self.fact(CAPE_VINE_RULES)
        if rules is None:
            return
        if set(rules.stats) != set(STATS):
            self.version.problem(f"CapeVineCapeRepo: the vine gives {rules.stats}, the rows hold {sorted(STATS)}")
            return
        for section in self.resolved_sections():
            for name, held in keyed_rows_of(self.version, Document, section).items():
                definition = ItemDefinition.parse(name, held.values)
                detail, equip = definition.detail, definition.equip
                if detail.type_gen != rules.kind or detail.level_req_to_craft == rules.uncraftable or equip is None:
                    continue
                self.add(name, _cape(name, equip, auto=name != rules.auto_skipped))


def _cape(name: str, equip: EquipBlock, *, auto: bool) -> CapeVineCape:
    first, second = equip.uq1_text != NO_BONUS, equip.uq2_text != NO_BONUS
    return CapeVineCape(
        item=name,
        weapon_power=equip.weapon_power, strength=equip.strength, agility=equip.agility,
        wisdom=equip.wisdom, luck=equip.luck, defence=equip.defence,
        bonus1_value=equip.uq1_value if first else None, bonus1_words=bonus_words(equip.uq1_text) if first else None,
        bonus2_value=equip.uq2_value if second else None, bonus2_words=bonus_words(equip.uq2_text) if second else None,
        bonuses=[CapeVineBonus(bonus=text, words=bonus_words(text), value=value)
                 for text, value in ((equip.uq1_text, equip.uq1_value), (equip.uq2_text, equip.uq2_value))
                 if text != NO_BONUS],
        auto_deposit=auto,
    )
