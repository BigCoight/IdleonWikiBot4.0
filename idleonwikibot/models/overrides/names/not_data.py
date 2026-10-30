"""The rows of ``overrides/names/not_data``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class NotDataSections(OverrideRow):
    """A row of ``[[sections]]``."""

    match: str
    why: str


class NotDataCode(OverrideRow):
    """A row of ``[[code]]``."""

    kind: str
    sample: str
    why: str


class NotDataFile(OverrideFile):
    """``overrides/names/not_data``."""

    stem: ClassVar[str] = "not_data"

    sections: list[NotDataSections] = []
    code: list[NotDataCode] = []
