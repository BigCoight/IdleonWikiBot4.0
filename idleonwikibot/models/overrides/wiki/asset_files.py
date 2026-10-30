"""The rows of ``overrides/wiki/asset_files``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class AssetFilesFile(OverrideFile):
    """``overrides/wiki/asset_files``."""

    stem: ClassVar[str] = "asset_files"

    files: dict[str, str] = {}
