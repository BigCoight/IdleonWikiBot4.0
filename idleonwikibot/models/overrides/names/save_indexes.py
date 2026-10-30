"""The rows of ``overrides/names/save_indexes``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class SaveIndexesEntry(OverrideRow):
    """A row of ``[[entry]]``."""

    container: str
    index: int | None = None
    name: str
    verdict: str
    source: str
    confidence: float | None = None
    evidence: str
    path: list[int] = []
    corroborated_by: str | None = None
    write_evidence: str | None = None
    span: list[int] = []
    unmatched: bool | None = None


class SaveIndexesFile(OverrideFile):
    """``overrides/names/save_indexes``."""

    stem: ClassVar[str] = "save_indexes"

    entry: list[SaveIndexesEntry] = []
