"""The rows of ``overrides/names/section_indexes``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class SectionIndexesEntry(OverrideRow):
    """A row of ``[[entry]]``."""

    section: str
    index: int
    name: str
    evidence: str
    first: str | None = None
    note: str | None = None


class SectionIndexesFile(OverrideFile):
    """``overrides/names/section_indexes``."""

    stem: ClassVar[str] = "section_indexes"

    entry: list[SectionIndexesEntry] = []
