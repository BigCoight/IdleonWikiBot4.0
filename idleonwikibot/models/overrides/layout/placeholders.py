"""The rows of ``overrides/layout/placeholders``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class PlaceholdersFile(OverrideFile):
    """``overrides/layout/placeholders``."""

    stem: ClassVar[str] = "placeholders"

    names: list[str] = []
