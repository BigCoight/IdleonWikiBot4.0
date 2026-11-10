"""Every repository at Tournament and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.account.tournament.leaderboard_board import (
    LeaderboardBoard as LeaderboardBoard,
)
from idleonwikibot.models.account.tournament.leaderboard_board import (
    LeaderboardDay as LeaderboardDay,
)
from idleonwikibot.models.account.tournament.leaderboard_board import (
    LeaderboardFirstScore as LeaderboardFirstScore,
)
from idleonwikibot.models.account.tournament.leaderboard_board import (
    LeaderboardPlace as LeaderboardPlace,
)
from idleonwikibot.models.account.tournament.leaderboard_board import (
    LeaderboardPlayer as LeaderboardPlayer,
)
from idleonwikibot.models.account.tournament.leaderboard_board import (
    LeaderboardRecord as LeaderboardRecord,
)
from idleonwikibot.models.account.tournament.tournament_division import (
    TournamentDivision as TournamentDivision,
)
from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentDivisionStanding as TournamentDivisionStanding,
)
from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentLootChange as TournamentLootChange,
)
from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentRaid as TournamentRaid,
)
from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentRaidOdds as TournamentRaidOdds,
)
from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentRaidReward as TournamentRaidReward,
)
from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentRaidSeasons as TournamentRaidSeasons,
)
from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentRaidSummary as TournamentRaidSummary,
)
from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentRosterEntry as TournamentRosterEntry,
)
from idleonwikibot.models.account.tournament.tournament_standing import (
    TournamentSeasonListing as TournamentSeasonListing,
)
from idleonwikibot.repos.account.tournament.leaderboard_board_repo import (
    LeaderboardBoardRepo as LeaderboardBoardRepo,
)
from idleonwikibot.repos.account.tournament.leaderboard_board_repo import (
    LeaderboardDayRepo as LeaderboardDayRepo,
)
from idleonwikibot.repos.account.tournament.leaderboard_board_repo import (
    LeaderboardFirstScoreRepo as LeaderboardFirstScoreRepo,
)
from idleonwikibot.repos.account.tournament.leaderboard_board_repo import (
    LeaderboardPlaceRepo as LeaderboardPlaceRepo,
)
from idleonwikibot.repos.account.tournament.leaderboard_board_repo import (
    LeaderboardPlayerRepo as LeaderboardPlayerRepo,
)
from idleonwikibot.repos.account.tournament.leaderboard_board_repo import (
    LeaderboardRecordRepo as LeaderboardRecordRepo,
)
from idleonwikibot.repos.account.tournament.tournament_division_repo import (
    TournamentDivisionRepo as TournamentDivisionRepo,
)
from idleonwikibot.repos.account.tournament.tournament_raid_day_repo import (
    TournamentLootChangeRepo as TournamentLootChangeRepo,
)
from idleonwikibot.repos.account.tournament.tournament_raid_day_repo import (
    TournamentRaidDifficultyRepo as TournamentRaidDifficultyRepo,
)
from idleonwikibot.repos.account.tournament.tournament_raid_day_repo import (
    TournamentRaidRewardRepo as TournamentRaidRewardRepo,
)
from idleonwikibot.repos.account.tournament.tournament_raid_day_repo import (
    TournamentRaidSummaryRepo as TournamentRaidSummaryRepo,
)
from idleonwikibot.repos.account.tournament.tournament_raid_day_repo import (
    TournamentRosterRepo as TournamentRosterRepo,
)
from idleonwikibot.repos.account.tournament.tournament_raid_names_record_facts import (
    TournamentRaidNamesRecordFacts as TournamentRaidNamesRecordFacts,
)
from idleonwikibot.repos.account.tournament.tournament_raid_odds_repo import (
    TournamentRaidOddsRepo as TournamentRaidOddsRepo,
)
from idleonwikibot.repos.account.tournament.tournament_season_listing_repo import (
    TournamentDivisionStandingRepo as TournamentDivisionStandingRepo,
)
from idleonwikibot.repos.account.tournament.tournament_season_listing_repo import (
    TournamentRaidSeasonsRepo as TournamentRaidSeasonsRepo,
)
from idleonwikibot.repos.account.tournament.tournament_season_listing_repo import (
    TournamentSeasonListingRepo as TournamentSeasonListingRepo,
)
