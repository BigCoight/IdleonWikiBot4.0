"""The rows of ``overrides/tables/dungeon_traits``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class DungeonTraitsSet(OverrideRow):
    """A row of ``[[set]]``."""

    name: str
    rank: int
    traits: int


class DungeonTraitsFile(OverrideFile):
    """``overrides/tables/dungeon_traits``."""

    stem: ClassVar[str] = "dungeon_traits"

    set: list[DungeonTraitsSet] = []
