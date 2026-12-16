"""The rows of ``overrides/names/ore_muncher_names``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class OreMuncherNamesMuncher(OverrideRow):
    """A row of ``[[muncher]]``."""

    index: int
    picture: str
    name: str
    monster: str


class OreMuncherNamesFile(OverrideFile):
    """``overrides/names/ore_muncher_names``."""

    stem: ClassVar[str] = "ore_muncher_names"

    family: str = ""

    muncher: list[OreMuncherNamesMuncher] = []
