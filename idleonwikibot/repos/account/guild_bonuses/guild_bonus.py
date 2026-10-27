"""GuildBonus: each guild bonus with how its screen draws it."""

from __future__ import annotations

from idleonwikibot.models.account.guild_bonuses.guild_bonus import (
    GuildBonus as GuildBonusModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.account.guild_bonuses.guild_bonus_repo import GuildBonusRepo
from idleonwikibot.repos.account.guild_bonuses.guild_bonus_screen_repo import (
    GuildBonusScreenRepo,
)


class GuildBonus(Combined[GuildBonusModel]):
    """Each guild bonus with how its screen draws it."""

    primary = GuildBonusRepo
    joins = (Join(GuildBonusScreenRepo, to="position", drop=("index",)),)
