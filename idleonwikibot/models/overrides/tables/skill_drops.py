"""The rows of ``overrides/tables/skill_drops``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class SkillDropsSkill(OverrideRow):
    """A row of ``[[skill]]``."""

    afk_type: str
    page: str
    label: str


class SkillDropsFile(OverrideFile):
    """``overrides/tables/skill_drops``."""

    stem: ClassVar[str] = "skill_drops"

    skill: list[SkillDropsSkill] = []
