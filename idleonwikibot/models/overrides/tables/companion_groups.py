"""The rows of ``overrides/tables/companion_groups``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class CompanionGroupsGroup(OverrideRow):
    """A row of ``[[group]]``."""

    order: int
    name: str
    glyph: str | None = None
    font: int | None = None
    seen: str | None = None
    weighted: bool | None = None


class CompanionGroupsFile(OverrideFile):
    """``overrides/tables/companion_groups``."""

    stem: ClassVar[str] = "companion_groups"

    group: list[CompanionGroupsGroup] = []
