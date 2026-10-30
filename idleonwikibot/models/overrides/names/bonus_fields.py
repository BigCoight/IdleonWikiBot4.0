"""The rows of ``overrides/names/bonus_fields``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class BonusFieldsField(OverrideRow):
    """A row of ``[[field]]``."""

    repository: str
    path: str
    verdict: str
    shape: str
    rows: int
    marked: int
    reason: str


class BonusFieldsFile(OverrideFile):
    """``overrides/names/bonus_fields``."""

    stem: ClassVar[str] = "bonus_fields"

    field: list[BonusFieldsField] = []
