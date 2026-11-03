"""CapeVineCape."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class CapeVineBonus(Model):
    """One of a cape's two bonus slots, as the item holds it: the vine scales ``value``."""

    value: Numeric
    #: The words after the value, as the item shows them (``% All Afk Gain``).
    words: str


class CapeVineCape(Model):
    """A cape the Cape Vine takes, with what it gives there before the vine's multiplier."""

    item: str
    #: The item's name, resolved from the item table.
    display_name: str = ""
    weapon_power: Count
    strength: Count
    agility: Count
    wisdom: Count
    luck: Count
    defence: Count
    bonuses: list[CapeVineBonus]
    #: Whether the vine takes it on its own once found; otherwise it is deposited from the inventory.
    auto_deposit: bool
