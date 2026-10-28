"""The ``skill_icons`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.general.skills.skill_icons import SKILL_ICONS
from idleonwikibot.models.general.skills.skill_icons import SkillIcons
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class SkillIconsFacts(OneRowFacts[SkillIcons]):
    """``skill_icons``, published as one row, ``skill_icons``: which picture the game draws as a
    skill's icon.
    """

    source_fact = SKILL_ICONS
    key = "skill_icons"
    place = Place("Skills")
