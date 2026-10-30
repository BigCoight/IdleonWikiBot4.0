"""Every repository at Achievements and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.account.achievements.achievement import (
    Achievement as Achievement,
)
from idleonwikibot.models.account.achievements.achievement_task import (
    AchievementTask as AchievementTask,
)
from idleonwikibot.models.account.achievements.steam_achievement import (
    SteamAchievement as SteamAchievement,
)
from idleonwikibot.models.account.achievements.steam_achievement import (
    SteamAchievementReward as SteamAchievementReward,
)
from idleonwikibot.repos.account.achievements.achievement_repo import (
    AchievementRepo as AchievementRepo,
)
from idleonwikibot.repos.account.achievements.achievement_task_facts import (
    AchievementTaskFacts as AchievementTaskFacts,
)
from idleonwikibot.repos.account.achievements.steam_achievement_repo import (
    SteamAchievementRepo as SteamAchievementRepo,
)
from idleonwikibot.repos.account.achievements.steam_achievement_reward_repo import (
    SteamAchievementRewardRepo as SteamAchievementRewardRepo,
)
