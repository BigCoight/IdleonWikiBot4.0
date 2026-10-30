"""The rows of ``overrides/tables/spelunking_amber``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class SpelunkingAmberTier(OverrideRow):
    """A row of ``[[tier]]``."""

    index: int
    denominator: int
    unlocked_by: int | None = None


class SpelunkingAmberFile(OverrideFile):
    """``overrides/tables/spelunking_amber``."""

    stem: ClassVar[str] = "spelunking_amber"

    tier: list[SpelunkingAmberTier] = []
