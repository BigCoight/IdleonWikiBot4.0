"""StandItem."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, ItemId, Numeric


class StandBonus(Model):
    """One of an item's bonus slots on a stand: the item's slot text, which the stand's total and the
    misc bonuses key it by, the words after the value (``% Drop Rate``), and the value."""

    bonus: str
    value: Numeric
    words: str


class StandItem(Model):
    """An item a stand takes (the Hat Rack's hats, the Cape Vine's capes), with what it gives there
    before the stand's multiplier.

    The two bonus slots are the item's own (``UQ1``, ``UQ2``), each a value and the words after it,
    none where the slot is empty; ``bonuses`` holds the same slots as a list, empty ones left out.
    """

    item: ItemId
    #: The item's name, resolved from the item table.
    display_name: str = ""
    weapon_power: Count
    strength: Count
    agility: Count
    wisdom: Count
    luck: Count
    defence: Count
    bonus1_value: Numeric | None = None
    #: The words after the first bonus's value, as the item shows them (``% All Afk Gain``).
    bonus1_words: str | None = None
    bonus2_value: Numeric | None = None
    bonus2_words: str | None = None
    bonuses: list[StandBonus] = []
    #: Whether the stand takes it on its own once found; otherwise it is deposited from the inventory.
    auto_deposit: bool
