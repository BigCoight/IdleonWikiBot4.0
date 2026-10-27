"""GuildBonus: each guild bonus with how its screen draws it."""

from __future__ import annotations

from idleonwikibot.models.misc.guild_bonus import GuildBonus as GuildBonusModel
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.misc.guild_bonus_repo import GuildBonusRepo
from idleonwikibot.repos.misc.guild_bonus_screen_repo import GuildBonusScreenRepo


class GuildBonus(Combined[GuildBonusModel]):
    """Each guild bonus with how its screen draws it."""

    primary = GuildBonusRepo
    joins = (Join(GuildBonusScreenRepo, to="position", drop=("index",)),)
