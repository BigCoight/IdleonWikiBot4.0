"""CapeVineCape."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.definition import NO_BONUS, EquipBlock, bonus_words


class CapeVineCape(Model):
    """A cape the Cape Vine takes, with what it gives there before the vine's multiplier.

    A cape's two bonus slots are the item's own (``UQ1``, ``UQ2``): each a value and the words
    after it, none where the slot is empty.
    """

    item: str
    #: The item's name, resolved from the item table.
    display_name: str = ""
    #: The item's equipment block: the stats the vine reads and its two bonus slots.
    equip: EquipBlock = Field(exclude=True)
    #: Whether the vine takes it on its own once found; otherwise it is deposited from the inventory.
    auto_deposit: bool

    def derived(self) -> dict[str, object]:
        """The stats the vine reads of the cape, then each bonus slot's value and words (``% All Afk Gain``),
        None for an empty slot."""
        equip = self.equip
        stats: dict[str, object] = {"weapon_power": equip.weapon_power, "strength": equip.strength,
                                    "agility": equip.agility, "wisdom": equip.wisdom, "luck": equip.luck,
                                    "defence": equip.defence}
        for at, (value, text) in enumerate(((equip.uq1_value, equip.uq1_text), (equip.uq2_value, equip.uq2_text)), 1):
            empty = text == NO_BONUS
            stats |= {f"bonus{at}_value": None if empty else value, f"bonus{at}_words": None if empty else bonus_words(text)}
        return stats
