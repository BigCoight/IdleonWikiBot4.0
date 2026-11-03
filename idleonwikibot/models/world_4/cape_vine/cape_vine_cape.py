"""CapeVineCape."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.definition import NO_BONUS, EquipBlock, bonus_words
from idleonwikibot.models._core.types import Numeric


class CapeVineBonus(Model):
    """One used bonus slot of a cape on the vine: the item's slot text, which the vine's total and
    the misc bonuses key it by, and its value before the vine's multiplier."""

    bonus: str
    #: The words after the value, as the item shows them (``% All Afk Gain``).
    words: str
    value: Numeric


class CapeVineCape(Model):
    """A cape the Cape Vine takes, with what it gives there before the vine's multiplier.

    A cape's two bonus slots are the item's own (``UQ1``, ``UQ2``): each a value and the words
    after it, none where the slot is empty; ``bonuses`` holds the used ones again as a list.
    """

    item: str
    #: The item's name, resolved from the item table.
    display_name: str = ""
    #: The item's equipment block: the stats the vine reads and its two bonus slots.
    equip: EquipBlock = Field(exclude=True)
    bonuses: list[CapeVineBonus] = []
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

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The used bonus slot ``slot`` reads: its value, fixed, before its words."""
        one = self.bonuses[slot or 0]
        return BonusFace(name=self.display_name, text=f"+{{{one.words}", fixed=one.value)
