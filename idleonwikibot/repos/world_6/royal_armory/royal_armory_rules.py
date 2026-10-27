"""RoyalArmoryRules: the Royal Armory's constants: its screen fills, marble drops and parchment drops."""

from __future__ import annotations

from idleonwikibot.facts.world7.armory_fills import ARMORY_FILLS, MARBLE_DROPS
from idleonwikibot.models.world_6.royal_armory.armory_fills import ArmoryFills
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.published import published
from idleonwikibot.repos.world_6.royal_armory.royal_parchment_drops_facts import (
    RoyalParchmentDropsFacts,
)

#: The one row's key: the primary's.
KEY = "armory"


class RoyalArmoryRules(Combined[ArmoryFills]):
    """The Royal Armory's constants: its screen fills, marble drops and parchment drops. One row, under the primary's key."""

    primary = published(ARMORY_FILLS)
    joins = (
        Join(published(MARBLE_DROPS), key=KEY),
        Join(RoyalParchmentDropsFacts, key=KEY),
    )
