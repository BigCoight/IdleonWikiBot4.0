"""The rows of ``overrides/layout/changelog_systems``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class ChangelogSystemsHide(OverrideRow):
    """``hide``."""

    labels: list[str]
    patterns: list[str]


class ChangelogSystemsPlaceholders(OverrideRow):
    """``placeholders``."""

    texts: list[str]
    phrases: list[str]


class ChangelogSystemsReadableEntry(OverrideRow):
    """``readable.<key>``."""

    hide: list[str] = []
    name: str | None = None
    rename: dict[str, str] = {}
    fill: str | None = None


class ChangelogSystemsFile(OverrideFile):
    """``overrides/layout/changelog_systems``."""

    stem: ClassVar[str] = "changelog_systems"

    hide: ChangelogSystemsHide
    placeholders: ChangelogSystemsPlaceholders
    readable: dict[str, ChangelogSystemsReadableEntry] = {}
