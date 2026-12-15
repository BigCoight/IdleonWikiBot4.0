"""StandItem."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.definition import NO_BONUS, EquipBlock, bonus_words
from idleonwikibot.models._core.types import Count, ItemId, Numeric
from idleonwikibot.models.items.worn_stat import WornStat


class StandBonus(Model):
    """One of an item's bonus slots on a stand: the item's slot text, which the stand's total and the
    misc bonuses key it by, the words after the value (``% Drop Rate``), and the value."""

    bonus: str
    value: Numeric
    words: str


class StandItem(Model):
    """An item a stand takes (the Hat Rack's hats, the Cape Vine's capes), with what it gives there
    before the stand's multiplier.

    The two bonus slots are the item's own (``UQ1``, ``UQ2``); ``bonuses`` holds the used ones, as the
    bonus index reads them.
    """

    item: ItemId
    #: The item's name, resolved from the item table.
    display_name: str = ""
    #: The item's equipment block: the stats the stand reads and its two bonus slots.
    equip: EquipBlock = Field(exclude=True)
    bonuses: list[StandBonus] = []
    #: Whether the stand takes it on its own once found; otherwise it is deposited from the inventory.
    auto_deposit: bool

    def amounts(self) -> dict[WornStat, Count]:
        """What it adds on its stand to each worn stat, nonzero only, in `WornStat`'s order."""
        equip = self.equip
        columns = {WornStat.WEAPON_POWER: equip.weapon_power, WornStat.STR: equip.strength, WornStat.AGI: equip.agility,
                   WornStat.WIS: equip.wisdom, WornStat.LUK: equip.luck, WornStat.DEFENCE: equip.defence}
        return {stat: columns[stat] for stat in WornStat if columns.get(stat)}

    def derived(self) -> dict[str, object]:
        """The stats the stand reads of the item, then each bonus slot's value and words (``% All Afk Gain``),
        None for an empty slot."""
        equip = self.equip
        stats: dict[str, object] = {"weapon_power": equip.weapon_power, "strength": equip.strength,
                                    "agility": equip.agility, "wisdom": equip.wisdom, "luck": equip.luck,
                                    "defence": equip.defence}
        for at, (value, text) in enumerate(((equip.uq1_value, equip.uq1_text), (equip.uq2_value, equip.uq2_text)), 1):
            empty = text == NO_BONUS
            stats |= {f"bonus{at}_value": None if empty else value, f"bonus{at}_words": None if empty else bonus_words(text)}
        return stats

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The used bonus slot ``slot`` reads: its value, fixed, before its words; the item's name alone where
        no slot is read (what it adds to the worn stats, which a page writes from the amounts)."""
        if slot is None:
            return BonusFace(name=self.display_name)
        one = self.bonuses[slot]
        return BonusFace(name=self.display_name, text=f"+{{{one.words}", fixed=one.value)
