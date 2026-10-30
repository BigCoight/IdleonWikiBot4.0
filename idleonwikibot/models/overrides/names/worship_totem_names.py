"""The rows of ``overrides/names/worship_totem_names``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class WorshipTotemNamesTotem(OverrideRow):
    """A row of ``[[totem]]``."""

    index: int
    achievement: str
    name: str


class WorshipTotemNamesFile(OverrideFile):
    """``overrides/names/worship_totem_names``."""

    stem: ClassVar[str] = "worship_totem_names"

    totem: list[WorshipTotemNamesTotem] = []
