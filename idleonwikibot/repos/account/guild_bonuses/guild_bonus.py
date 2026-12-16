"""GuildBonus: each guild bonus with how its screen draws it."""

from __future__ import annotations

from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.account.guild_bonuses.guild_bonus import (
    GuildBonus as GuildBonusModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.account.guild_bonuses.guild_bonus_repo import GuildBonusRepo
from idleonwikibot.repos.account.guild_bonuses.guild_bonus_screen_repo import (
    GuildBonusScreenRepo,
)


class GuildBonusRow(GuildBonusModel, WordsInBonus):
    """A guild bonus with how its screen draws it."""

    continued: str | None = None
    inverse_of: Numeric | None = None
    members_from: Numeric | None = None


class GuildBonus(Combined[GuildBonusRow]):
    """Each guild bonus with how its screen draws it."""

    primary = GuildBonusRepo
    joins = (Join(GuildBonusScreenRepo, to="position", drop=("index",)),)
