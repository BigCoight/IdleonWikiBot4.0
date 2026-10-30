"""The rows of ``overrides/names/asset_families``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class AssetFamiliesFamily(OverrideRow):
    """A row of ``[[family]]``."""

    prefix: str
    repo: str
    offset: int | None = None
    evidence: str
    note: str | None = None
    key: str | None = None
    verdict: str | None = None
    confidence: float | None = None


class AssetFamiliesFile(OverrideFile):
    """``overrides/names/asset_families``."""

    stem: ClassVar[str] = "asset_families"

    family: list[AssetFamiliesFamily] = []
