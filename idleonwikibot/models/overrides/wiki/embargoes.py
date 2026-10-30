"""The rows of ``overrides/wiki/embargoes``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class EmbargoesEmbargo(OverrideRow):
    """A row of ``[[embargo]]``."""

    page: str | None = None
    lifted: bool
    assets: list[str] = []
    why: str
    name: str | None = None


class EmbargoesFile(OverrideFile):
    """``overrides/wiki/embargoes``."""

    stem: ClassVar[str] = "embargoes"

    embargo: list[EmbargoesEmbargo] = []
