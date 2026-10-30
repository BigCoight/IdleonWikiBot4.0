"""The rows of ``overrides/tables/sailing_islands``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class SailingIslandsFile(OverrideFile):
    """``overrides/tables/sailing_islands``."""

    stem: ClassVar[str] = "sailing_islands"

    names: list[str] = []
