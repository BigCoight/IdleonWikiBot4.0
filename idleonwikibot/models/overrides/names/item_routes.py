"""The rows of ``overrides/names/item_routes``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class ItemRoutesRoute(OverrideRow):
    """A row of ``[[route]]``."""

    repository: str
    verdict: str
    fields: str
    sample: int
    reason: str


class ItemRoutesFile(OverrideFile):
    """``overrides/names/item_routes``."""

    stem: ClassVar[str] = "item_routes"

    route: list[ItemRoutesRoute] = []
