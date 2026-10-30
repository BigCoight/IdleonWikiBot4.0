"""The rows of ``overrides/tables/enemy_pages``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class EnemyPagesPage(OverrideRow):
    """A row of ``[[page]]``."""

    monster: str
    title: str


class EnemyPagesPlace(OverrideRow):
    """A row of ``[[place]]``."""

    monster: str
    area: str | None = None
    world: str | None = None
    where: str | None = None


class EnemyPagesFile(OverrideFile):
    """``overrides/tables/enemy_pages``."""

    stem: ClassVar[str] = "enemy_pages"

    page: list[EnemyPagesPage] = []
    place: list[EnemyPagesPlace] = []
