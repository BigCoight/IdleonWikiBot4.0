"""Every repository at Server and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.leaderboard_history import (
    LeaderboardHistory as LeaderboardHistory,
)
from idleonwikibot.models.plumbing.server.pet_mart_gem_day import (
    PetMartGemDay as PetMartGemDay,
)
from idleonwikibot.models.plumbing.server.server_reading import (
    ServerReading as ServerReading,
)
from idleonwikibot.models.plumbing.server.server_var import ServerVar as ServerVar
from idleonwikibot.models.plumbing.server.server_var_reading import (
    ServerVarReading as ServerVarReading,
)
from idleonwikibot.models.plumbing.server.tournament_division_points import (
    TournamentDivisionPoints as TournamentDivisionPoints,
)
from idleonwikibot.models.plumbing.server.tournament_level_up import (
    TournamentLevelUp as TournamentLevelUp,
)
from idleonwikibot.models.plumbing.server.tournament_level_up_history import (
    TournamentLevelUpHistory as TournamentLevelUpHistory,
)
from idleonwikibot.models.plumbing.server.tournament_raid_lineup import (
    TournamentRaidLineup as TournamentRaidLineup,
)
from idleonwikibot.models.plumbing.server.tournament_raid_lineup import (
    TournamentRaidLineupHistory as TournamentRaidLineupHistory,
)
from idleonwikibot.models.plumbing.server.tournament_raid_loot import (
    TournamentRaidLoot as TournamentRaidLoot,
)
from idleonwikibot.models.plumbing.server.tournament_raid_loot import (
    TournamentRaidLootHistory as TournamentRaidLootHistory,
)
from idleonwikibot.models.plumbing.server.tournament_season import (
    TournamentSeason as TournamentSeason,
)
from idleonwikibot.models.plumbing.server.tournament_shop_history import (
    TournamentShopHistory as TournamentShopHistory,
)
from idleonwikibot.models.plumbing.server.tournament_shop_item import (
    TournamentShopItem as TournamentShopItem,
)
from idleonwikibot.repos.plumbing.server.leaderboard_history_repo import (
    LeaderboardHistoryRepo as LeaderboardHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.pet_mart_gem_history_repo import (
    PetMartGemHistoryRepo as PetMartGemHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.server_reading_repo import (
    LeaderboardReadingRepo as LeaderboardReadingRepo,
)
from idleonwikibot.repos.plumbing.server.server_reading_repo import (
    TournamentReadingRepo as TournamentReadingRepo,
)
from idleonwikibot.repos.plumbing.server.server_var_history_repo import (
    ServerVarHistoryRepo as ServerVarHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.server_var_repo import (
    ServerVarRepo as ServerVarRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_division_points_repo import (
    TournamentDivisionPointsRepo as TournamentDivisionPointsRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_level_up_history_repo import (
    TournamentLevelUpHistoryRepo as TournamentLevelUpHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_level_up_repo import (
    TournamentLevelUpRepo as TournamentLevelUpRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_history_repo import (
    TournamentRaidLineupHistoryRepo as TournamentRaidLineupHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_history_repo import (
    TournamentRaidLootHistoryRepo as TournamentRaidLootHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_repo import (
    TournamentRaidLineupRepo as TournamentRaidLineupRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_raid_repo import (
    TournamentRaidLootRepo as TournamentRaidLootRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_season_repo import (
    TournamentSeasonRepo as TournamentSeasonRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import (
    TournamentShopHistoryRepo as TournamentShopHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_shop_item_repo import (
    TournamentShopItemRepo as TournamentShopItemRepo,
)
