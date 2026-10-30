"""The rows of ``overrides/layout/changelog_pages``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class ChangelogPagesFile(OverrideFile):
    """``overrides/layout/changelog_pages``."""

    stem: ClassVar[str] = "changelog_pages"

    excluded: list[str] = []
