"""The rows of ``overrides/wiki/talent_names``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class TalentNamesTalent(OverrideRow):
    """A row of ``[[talent]]``."""

    ours: str
    name: str
    why: str


class TalentNamesFile(OverrideFile):
    """``overrides/wiki/talent_names``."""

    stem: ClassVar[str] = "talent_names"

    talent: list[TalentNamesTalent] = []
