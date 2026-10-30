"""The rows of ``overrides/wiki/world_titles``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class WorldTitlesWorld(OverrideRow):
    """A row of ``[[world]]``."""

    number: int
    title: str


class WorldTitlesFile(OverrideFile):
    """``overrides/wiki/world_titles``."""

    stem: ClassVar[str] = "world_titles"

    world: list[WorldTitlesWorld] = []
