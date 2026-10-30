"""The rows of ``overrides/layout/scale_families``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class ScaleFamiliesFamily(OverrideRow):
    """A row of ``[[family]]``."""

    prefix: str
    note: str


class ScaleFamiliesFile(OverrideFile):
    """``overrides/layout/scale_families``."""

    stem: ClassVar[str] = "scale_families"

    family: list[ScaleFamiliesFamily] = []
