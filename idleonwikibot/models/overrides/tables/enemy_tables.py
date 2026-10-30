"""The rows of ``overrides/tables/enemy_tables``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class EnemyTablesFile(OverrideFile):
    """``overrides/tables/enemy_tables``."""

    stem: ClassVar[str] = "enemy_tables"

    maps_per_world: int
    nav_categories: list[str]
    ignored_enemies: list[str]
    bosses: list[str]
    difficulties: list[str]
    boss_attacks: dict[str, list[str]]
    crystals: dict[str, str]
