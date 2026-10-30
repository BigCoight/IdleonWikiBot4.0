"""The rows of ``overrides/tables/gem_shop``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class GemShopSection(OverrideRow):
    """A row of ``[[section]]``."""

    group: int
    tab: str
    names: list[str]


class GemShopFile(OverrideFile):
    """``overrides/tables/gem_shop``."""

    stem: ClassVar[str] = "gem_shop"

    section: list[GemShopSection] = []
