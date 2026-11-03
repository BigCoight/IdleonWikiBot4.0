"""Dungeon keychains."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models.items.stat_item import StatItem


class KeychainItem(StatItem):
    """A keychain, whose bonuses are rolled or fixed.

    A keychain with an entry in `DungeonKeychainBonusRepo` rolls its first bonus
    from the tiers listed there, and the game's ``keychainn`` draws a second
    bonus from the same tier's rows (a copy of the first 22.5% of the time).
    That second bonus is not a value the game stores, so ``misc_2`` is empty and
    :attr:`second_bonus_rolled` records that it is rolled.

    A keychain without an entry keeps the bonuses its ``UQ`` fields carry.
    """

    #: Whether a second bonus is rolled from the same rows as the first.
    second_bonus_rolled: bool = False

    def second_bonus(self) -> tuple[str, bool]:
        return self.misc_2, self.second_bonus_rolled

    @classmethod
    def from_definition(
        cls, definition: ItemDefinition, bonus: str = ""
    ) -> Self:
        """Build a keychain.

        Args:
            definition: The item's entry.
            bonus: The rolled first bonus, rendered by the repository from
                `DungeonKeychainBonusRepo`. Empty where the keychain has no entry
                there, and its ``UQ`` bonuses are kept.
        """
        stats = cls.stats(definition)
        if not bonus:
            return cls(**stats)
        return cls(**{**stats, "misc_1": bonus, "misc_2": "",
                      "second_bonus_rolled": True})
