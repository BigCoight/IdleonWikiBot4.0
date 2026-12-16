"""Every bonus one keychain type can roll.

Named a letter apart from :mod:`keychain_bonus` on purpose: the two models are
the row and the group of rows, and there is no other honest pair of names for
that. Renaming either class would rename an exported TypeScript interface.
"""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.term_row import TermKey
from idleonwikibot.models._core.types import ShippedName
from idleonwikibot.models.world_1.dungeons.keychains.dungeon_keychain_bonus import (
    DungeonKeychainBonus,
)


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
    #: The keychain tier, 1 to 3, whose keychains can roll this one's bonuses:
    #: `RANDOlist[45 + tier - 1]` lists the rows a tier draws from. `None`
    #: where no tier's list names it.
    tier: int | None = None


    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The keychain bonus the slot reads, by its three tiers."""
        one = self.bonuses[slot or 0]
        return BonusFace(name=self.display_name, text=f"+{{ {one.bonus}", tiers=[one.lvl1, one.lvl2, one.lvl3])

    def term_keys(self) -> list[tuple[TermKey, int | None]]:
        """The keys a stat formula's term finds the keychain by: each bonus's words, with the bonus it names."""
        return [(str(one.bonus), at) for at, one in enumerate(self.bonuses)]
