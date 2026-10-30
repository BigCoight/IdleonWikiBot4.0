"""The rows of ``overrides/wiki/doubled_pictures``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class DoubledPicturesFamily(OverrideRow):
    """A row of ``[[family]]``."""

    asset: str
    file: str
    limit: str


class DoubledPicturesFile(OverrideFile):
    """``overrides/wiki/doubled_pictures``."""

    stem: ClassVar[str] = "doubled_pictures"

    family: list[DoubledPicturesFamily] = []
