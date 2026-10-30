"""The rows of ``overrides/names/unread_bonuses``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class UnreadBonusesRow(OverrideRow):
    """A row of ``[[row]]``."""

    repository: str
    key: str | None = None
    kind: str
    text: str
    why: str


class UnreadBonusesFile(OverrideFile):
    """``overrides/names/unread_bonuses``."""

    stem: ClassVar[str] = "unread_bonuses"

    row: list[UnreadBonusesRow] = []
