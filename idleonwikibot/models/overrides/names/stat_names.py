"""The rows of ``overrides/names/stat_names``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class StatNamesStat(OverrideRow):
    """A row of ``[[stat]]``."""

    rule: str
    name: str


class StatNamesStore(OverrideRow):
    """A row of ``[[store]]``."""

    rule: str
    into: str
    name: str
    labels: str
    evidence: str


class StatNamesView(OverrideRow):
    """A row of ``[[view]]``."""

    rule: str
    target: str
    name: str
    evidence: str


class StatNamesFile(OverrideFile):
    """``overrides/names/stat_names``."""

    stem: ClassVar[str] = "stat_names"

    stat: list[StatNamesStat] = []
    store: list[StatNamesStore] = []
    view: list[StatNamesView] = []
