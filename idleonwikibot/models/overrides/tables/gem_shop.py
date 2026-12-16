"""The rows of ``overrides/tables/gem_shop``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class GemShopSection(OverrideRow):
    """A row of ``[[section]]``."""

    group: int
    tab: str = ""
    names: list[str]

    def name_of(self, position: int) -> str:
        """The name of the group's list at ``position``; empty where the file names none."""
        return self.names[position] if position < len(self.names) else ""


class GemShopFile(OverrideFile):
    """``overrides/tables/gem_shop``."""

    stem: ClassVar[str] = "gem_shop"

    section: list[GemShopSection] = []

    def of_group(self, group: int) -> GemShopSection:
        """The row naming ``group``'s tab and lists; an empty one where the file names none."""
        return next((one for one in self.section if one.group == group), GemShopSection(group=group, names=[]))
