"""The rows of ``overrides/archive/versions``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class VersionsVersion(OverrideRow):
    """A row of ``[[version]]``."""

    sha256: str
    label: str
    steam_build: bool | str
    manifest: bool | str | None = None


class VersionsFile(OverrideFile):
    """``overrides/archive/versions``."""

    stem: ClassVar[str] = "versions"

    version: list[VersionsVersion] = []
