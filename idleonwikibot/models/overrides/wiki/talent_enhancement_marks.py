"""The rows of ``overrides/wiki/talent_enhancement_marks``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class TalentEnhancementMarksMark(OverrideRow):
    """A row of ``[[mark]]``."""

    talent: str
    mark: str
    note: str


class TalentEnhancementMarksFile(OverrideFile):
    """``overrides/wiki/talent_enhancement_marks``."""

    stem: ClassVar[str] = "talent_enhancement_marks"

    mark: list[TalentEnhancementMarksMark] = []
