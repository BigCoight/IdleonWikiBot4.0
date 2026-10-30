"""The rows of ``overrides/layout/asset_groups``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class AssetGroupsGroup(OverrideRow):
    """A row of ``[[group]]``."""

    name: str
    families: list[str]


class AssetGroupsFile(OverrideFile):
    """``overrides/layout/asset_groups``."""

    stem: ClassVar[str] = "asset_groups"

    group: list[AssetGroupsGroup] = []
