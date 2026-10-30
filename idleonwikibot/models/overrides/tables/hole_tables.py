"""The rows of ``overrides/tables/hole_tables``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class HoleTablesFile(OverrideFile):
    """``overrides/tables/hole_tables``."""

    stem: ClassVar[str] = "hole_tables"

    harp_notes: list[str] = []
