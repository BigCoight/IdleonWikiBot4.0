"""Every repository at Farming and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.world_6.exotic_market import (
    ExoticMarketUpgrade as ExoticMarketUpgrade,
)
from idleonwikibot.models.world_6.farming.crop_scientist.farming_crop_scientist import (
    FarmingCropScientist as FarmingCropScientist,
)
from idleonwikibot.models.world_6.farming.farming_crop import FarmingCrop as FarmingCrop
from idleonwikibot.models.world_6.farming.farming_market.farming_market_upgrade import (
    FarmingMarketUpgrade as FarmingMarketUpgrade,
)
from idleonwikibot.models.world_6.farming.farming_seed import FarmingSeed as FarmingSeed
from idleonwikibot.models.world_6.farming.land_ranks.farming_land_rank_upgrade import (
    FarmingLandRankUpgrade as FarmingLandRankUpgrade,
)
from idleonwikibot.models.world_6.farming.medal_seeds import MedalSeeds as MedalSeeds
from idleonwikibot.models.world_6.farming.stickers.farming_event_sticker import (
    FarmingEventSticker as FarmingEventSticker,
)
from idleonwikibot.models.world_6.farming.stickers.farming_sticker import (
    FarmingSticker as FarmingSticker,
)
from idleonwikibot.repos.world_6.farming.crop_scientist.farming_crop_scientist_repo import (
    FarmingCropScientistRepo as FarmingCropScientistRepo,
)
from idleonwikibot.repos.world_6.farming.exotic_market.exotic_market_upgrade_repo import (
    ExoticMarketUpgradeRepo as ExoticMarketUpgradeRepo,
)
from idleonwikibot.repos.world_6.farming.farming_crop_repo import (
    FarmingCropRepo as FarmingCropRepo,
)
from idleonwikibot.repos.world_6.farming.farming_market.farming_market_upgrade_repo import (
    FarmingMarketUpgradeRepo as FarmingMarketUpgradeRepo,
)
from idleonwikibot.repos.world_6.farming.farming_seed_repo import (
    FarmingSeedRepo as FarmingSeedRepo,
)
from idleonwikibot.repos.world_6.farming.land_ranks.farming_land_rank_upgrade_repo import (
    FarmingLandRankUpgradeRepo as FarmingLandRankUpgradeRepo,
)
from idleonwikibot.repos.world_6.farming.medal_seeds_facts import (
    MedalSeedsFacts as MedalSeedsFacts,
)
from idleonwikibot.repos.world_6.farming.stickers.farming_event_sticker_repo import (
    FarmingEventStickerRepo as FarmingEventStickerRepo,
)
from idleonwikibot.repos.world_6.farming.stickers.farming_sticker_repo import (
    FarmingStickerRepo as FarmingStickerRepo,
)
