"""The rows of ``overrides/wiki/source_names``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class SourceNamesSource(OverrideRow):
    """A row of ``[[source]]``."""

    reference: str
    name: str
    page: str


class SourceNamesFile(OverrideFile):
    """``overrides/wiki/source_names``."""

    stem: ClassVar[str] = "source_names"

    source: list[SourceNamesSource] = []
