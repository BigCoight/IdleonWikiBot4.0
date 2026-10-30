"""The rows of ``overrides/tables/flurbo_keychains``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class FlurboKeychainsDice(OverrideRow):
    """A row of ``[[dice]]``."""

    item: str
    tiers: list[int]


class FlurboKeychainsFile(OverrideFile):
    """``overrides/tables/flurbo_keychains``."""

    stem: ClassVar[str] = "flurbo_keychains"

    dice: list[FlurboKeychainsDice] = []
