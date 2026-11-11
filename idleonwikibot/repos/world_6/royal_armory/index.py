"""Every repository at Royal Armory and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.tiered_upgrade import ArmoryUpgrade as ArmoryUpgrade
from idleonwikibot.models.world_6.royal_armory.armory_fills import (
    ArmoryFills as ArmoryFills,
)
from idleonwikibot.models.world_6.royal_armory.armory_fills import (
    MarbleDrops as MarbleDrops,
)
from idleonwikibot.models.world_6.royal_armory.outpost_command_rank import (
    OutpostCommandRank as OutpostCommandRank,
)
from idleonwikibot.models.world_6.royal_armory.royal_outpost import (
    RoyalOutpost as RoyalOutpost,
)
from idleonwikibot.models.world_6.royal_armory.royal_parchment_drops import (
    RoyalParchmentDrops as RoyalParchmentDrops,
)
from idleonwikibot.models.world_6.royal_armory.royal_resource import (
    RoyalResource as RoyalResource,
)
from idleonwikibot.models.world_6.royal_statues.royal_listing import (
    OutpostListing as OutpostListing,
)
from idleonwikibot.repos.world_6.royal_armory.armory_fills_facts import (
    ArmoryFillsFacts as ArmoryFillsFacts,
)
from idleonwikibot.repos.world_6.royal_armory.armory_upgrade_repo import (
    ArmoryUpgradeRepo as ArmoryUpgradeRepo,
)
from idleonwikibot.repos.world_6.royal_armory.marble_drops_facts import (
    MarbleDropsFacts as MarbleDropsFacts,
)
from idleonwikibot.repos.world_6.royal_armory.outpost_command_rank_facts import (
    OutpostCommandRankFacts as OutpostCommandRankFacts,
)
from idleonwikibot.repos.world_6.royal_armory.royal_armory_rules import (
    RoyalArmoryRules as RoyalArmoryRules,
)
from idleonwikibot.repos.world_6.royal_armory.royal_outpost_repo import (
    RoyalOutpostRepo as RoyalOutpostRepo,
)
from idleonwikibot.repos.world_6.royal_armory.royal_parchment_drops_facts import (
    RoyalParchmentDropsFacts as RoyalParchmentDropsFacts,
)
from idleonwikibot.repos.world_6.royal_armory.royal_resource_repo import (
    RoyalResourceRepo as RoyalResourceRepo,
)
from idleonwikibot.repos.world_6.royal_statues.royal_listing_repo import (
    OutpostListingRepo as OutpostListingRepo,
)
