"""The rows of ``overrides/names/filler_item_names``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class FillerItemName(OverrideRow):
    """A row of ``[[filler]]``."""

    name: str
    real: list[str] = []


class FillerItemNamesFile(OverrideFile):
    """``overrides/names/filler_item_names``."""

    stem: ClassVar[str] = "filler_item_names"

    filler: list[FillerItemName] = []
