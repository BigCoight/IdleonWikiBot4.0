"""The rows of ``overrides/names/royal_statue_names``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class RoyalStatueNamesStatue(OverrideRow):
    """A row of ``[[statue]]``."""

    glyph: str
    name: str


class RoyalStatueNamesFile(OverrideFile):
    """``overrides/names/royal_statue_names``."""

    stem: ClassVar[str] = "royal_statue_names"

    statue: list[RoyalStatueNamesStatue] = []
