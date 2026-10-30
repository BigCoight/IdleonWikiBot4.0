"""The rows of ``overrides/tables/colosseums``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class ColosseumsFile(OverrideFile):
    """``overrides/tables/colosseums``."""

    stem: ClassVar[str] = "colosseums"

    names: list[str] = []
