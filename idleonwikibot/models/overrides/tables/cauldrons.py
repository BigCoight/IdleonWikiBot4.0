"""The rows of ``overrides/tables/cauldrons``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class CauldronsFile(OverrideFile):
    """``overrides/tables/cauldrons``."""

    stem: ClassVar[str] = "cauldrons"

    after: list[str] = []
    spellings: dict[str, str] = {}
