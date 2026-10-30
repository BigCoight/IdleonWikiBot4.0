"""The rows of ``overrides/wiki/table_pictures``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class TablePicturesPicture(OverrideRow):
    """A row of ``[[picture]]``."""

    subject: str
    table: str
    row: str
    field: str
    asset: str | None = None
    file: str | None = None


class TablePicturesFile(OverrideFile):
    """``overrides/wiki/table_pictures``."""

    stem: ClassVar[str] = "table_pictures"

    picture: list[TablePicturesPicture] = []
