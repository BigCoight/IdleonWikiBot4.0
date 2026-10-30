"""The rows of ``overrides/sprites/sprite_sheets``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class SpriteSheetsFile(OverrideFile):
    """``overrides/sprites/sprite_sheets``."""

    stem: ClassVar[str] = "sprite_sheets"
