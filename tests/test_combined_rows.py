"""A combined repository's row is declared, and the class refuses one that does not hold its joins as their sources do."""

from __future__ import annotations

import pytest

from idleonwikibot.models.account.guild_bonuses.guild_bonus import (
    GuildBonus as GuildBonusModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.combined_captures import combined_repositories
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.account.guild_bonuses.guild_bonus_repo import GuildBonusRepo
from idleonwikibot.repos.account.guild_bonuses.guild_bonus_screen_repo import (
    GuildBonusScreenRepo,
)


class _ShortRow(GuildBonusModel):
    continued: str | None = None


class _WrongRow(GuildBonusModel):
    continued: int | None = None
    inverse_of: float | None = None
    members_from: float | None = None


def test_a_row_lacking_a_joined_field_is_refused() -> None:
    with pytest.raises(TypeError, match="lacks GuildBonusScreenRepo's field inverse_of"):
        class _Short(Combined[_ShortRow]):
            primary = GuildBonusRepo
            joins = (Join(GuildBonusScreenRepo, to="position", drop=("index",)),)
        assert _Short.primary is GuildBonusRepo


def test_a_joined_field_typed_otherwise_than_its_source_is_refused() -> None:
    with pytest.raises(TypeError, match=r"_WrongRow.continued is not GuildBonusScreenRepo's type"):
        class _Wrong(Combined[_WrongRow]):
            primary = GuildBonusRepo
            joins = (Join(GuildBonusScreenRepo, to="position", drop=("index",)),)
        assert _Wrong.primary is GuildBonusRepo


def test_every_combined_repository_declares_its_row_beside_it() -> None:
    found = combined_repositories()
    assert len(found) >= 29
    assert all(one.model_class().__module__ == one.__module__ and one.model_class().__name__ == f"{one.__name__}Row" for one in found)
