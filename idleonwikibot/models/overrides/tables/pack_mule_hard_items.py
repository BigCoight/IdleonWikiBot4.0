"""The rows of ``overrides/tables/pack_mule_hard_items``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class PackMuleHardItem(OverrideRow):
    """A row of ``[[item]]``: an item's internal name, and its name as the wiki writes it."""

    item: str
    name: str


class PackMuleHardItemsFile(OverrideFile):
    """``overrides/tables/pack_mule_hard_items``."""

    stem: ClassVar[str] = "pack_mule_hard_items"

    item: list[PackMuleHardItem] = []
