"""Dungeon keychains."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models.item.definition import ItemDefinition
from idleonwikibot.models.item.specific.stat_item import StatItem

#: What a keychain's second bonus is. It is not a value at all: the second roll
#: comes off a table the wiki documents, and the game's own ``UQ2`` columns are
#: unused on keychains. 3.0 published this link and it is kept as-is.
MISC_2_TABLE = "[[Keychains#Misc 2 Rolling|Misc 2 Table]]"


class KeychainItem(StatItem):
    """A keychain, whose two bonus slots come from elsewhere.

    The first is rolled from `KeychainBonusRepo`, which lists three tiers per
    keychain; the second is a table on the wiki rather than anything in the
    game's data. Both replace the ``UQ`` slots a normal equipment item uses.
    """

    @classmethod
    def from_definition(
        cls, definition: ItemDefinition, bonus: str = ""
    ) -> Self:
        """Build a keychain.

        Args:
            definition: The item's entry.
            bonus: The rolled first bonus, rendered by the repository from
                `KeychainBonusRepo`. Empty where the keychain has no entry
                there, which is what 3.0 published for the same case.
        """
        return cls(**{**cls.stats(definition), "misc_1": bonus,
                      "misc_2": MISC_2_TABLE})
