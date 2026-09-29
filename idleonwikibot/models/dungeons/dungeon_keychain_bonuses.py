"""Every bonus one keychain type can roll.

Named a letter apart from :mod:`keychain_bonus` on purpose: the two models are
the row and the group of rows, and there is no other honest pair of names for
that. Renaming either class would rename an exported TypeScript interface.
"""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.dungeons.dungeon_keychain_bonus import DungeonKeychainBonus
from idleonwikibot.models.types import ShippedName


class DungeonKeychainBonuses(Model):
    """Every bonus available to one keychain type.

    The section lists one bonus per row, repeating the keychain name, so rows are
    gathered rather than mapped one to one.
    """

    name: str
    bonuses: list[DungeonKeychainBonus] = []
    #: The keychain item's shipped name -- `EquipmentKeychain0` is
    #: `Simple Key Chain`. `name` above is the internal id.
    display_name: ShippedName = None


    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
