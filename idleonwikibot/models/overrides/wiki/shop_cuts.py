"""The rows of ``overrides/wiki/shop_cuts``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class ShopCutsCut(OverrideRow):
    """A row of ``[[cut]]``."""

    map: str
    animation: str
    box: list[int] = []
    file: str | None = None
    alone: list[str] = []


class ShopCutsFile(OverrideFile):
    """``overrides/wiki/shop_cuts``."""

    stem: ClassVar[str] = "shop_cuts"

    cut: list[ShopCutsCut] = []
