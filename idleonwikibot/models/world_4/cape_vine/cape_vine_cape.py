"""CapeVineCape."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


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
    bonuses: list[CapeVineBonus] = []
    #: Whether the vine takes it on its own once found; otherwise it is deposited from the inventory.
    auto_deposit: bool
