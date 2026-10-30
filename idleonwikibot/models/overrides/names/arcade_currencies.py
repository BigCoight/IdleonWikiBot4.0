"""The rows of ``overrides/names/arcade_currencies``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.currency import CountedCurrency
from idleonwikibot.models._core.override_row import OverrideFile


class ArcadeCurrenciesFile(OverrideFile):
    """``overrides/names/arcade_currencies``."""

    stem: ClassVar[str] = "arcade_currencies"

    currency: list[CountedCurrency] = []
