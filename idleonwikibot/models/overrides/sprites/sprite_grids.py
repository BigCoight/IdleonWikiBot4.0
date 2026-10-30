"""The rows of ``overrides/sprites/sprite_grids``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class SpriteGridsGrid(OverrideRow):
    """A row of ``[[grid]]``."""

    monster: str
    sheet: str
    columns: int
    rows: int
    note: str


class SpriteGridsFile(OverrideFile):
    """``overrides/sprites/sprite_grids``."""

    stem: ClassVar[str] = "sprite_grids"

    grid: list[SpriteGridsGrid] = []
