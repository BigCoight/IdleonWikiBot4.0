"""The rows of ``overrides/names/skill_exp_rules``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class SkillExpRule(OverrideRow):
    """A row of ``[[skill]]``: a skill by its number, 1 the first, and the rule its EXP is worked out by."""

    number: int
    rule: str
    evidence: str


class SkillExpRulesFile(OverrideFile):
    """``overrides/names/skill_exp_rules``."""

    stem: ClassVar[str] = "skill_exp_rules"

    skill: list[SkillExpRule] = []
